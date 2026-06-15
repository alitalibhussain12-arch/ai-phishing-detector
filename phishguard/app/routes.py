import os
import json
from flask import request, render_template, redirect, url_for, flash, jsonify
from .analyzer import summarize_analysis
from .models import initialize_db, save_analysis, fetch_history
from ..ml.train import load_saved_model
from ..ml.features import sanitize_text


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() == "eml"


def determine_risk_level(score: float) -> str:
    if score >= 0.85:
        return "Critical"
    if score >= 0.7:
        return "High"
    if score >= 0.4:
        return "Medium"
    return "Low"


def analyze_email_content(raw_text: str) -> dict:
    analysis = summarize_analysis(raw_text)
    model, vectorizer = load_saved_model()
    if model and vectorizer:
        text = sanitize_text(f"{analysis['subject']} {analysis['body']}")
        x = vectorizer.transform([text])
        probability = float(model.predict_proba(x)[0][1]) if hasattr(model, "predict_proba") else 0.0
        prediction = model.predict(x)[0]
        result = "PHISHING" if prediction == 1 else "SAFE"
    else:
        probability = 0.0
        result = "SAFE"
    score = round(probability, 2)
    risk = determine_risk_level(score)
    reasons = analysis["reasons"] + analysis["header_reasons"]
    save_analysis(analysis["sender"], analysis["subject"], result, score, risk, json.dumps(reasons))
    return {
        "result": result,
        "score": score,
        "risk_level": risk,
        "reasons": reasons,
        **analysis
    }


def register_routes(app):
    initialize_db()

    @app.route("/", methods=["GET", "POST"])
    def index():
        analysis = None
        if request.method == "POST":
            raw_email = ""
            if "email_file" in request.files:
                uploaded_file = request.files["email_file"]
                if uploaded_file and allowed_file(uploaded_file.filename):
                    raw_email = uploaded_file.stream.read().decode("utf-8", errors="replace")
                else:
                    flash("Invalid file type. Only .eml uploads are allowed.", "danger")
                    return redirect(url_for("index"))
            else:
                raw_email = request.form.get("email_content", "")
            if raw_email:
                analysis = analyze_email_content(raw_email)
        return render_template("index.html", analysis=analysis)

    @app.route("/history")
    def history():
        records = fetch_history()
        return render_template("history.html", records=records)

    @app.route("/analyze", methods=["POST"])
    def api_analyze():
        data = request.get_json(force=True, silent=True)
        if not data or "email" not in data:
            return jsonify({"error": "Missing email payload."}), 400
        result = analyze_email_content(data["email"])
        return jsonify(result)

    @app.route("/train", methods=["POST"])
    def api_train():
        data = request.get_json(force=True, silent=True)
        if not data or "dataset_path" not in data:
            return jsonify({"error": "Missing dataset_path payload."}), 400
        from ..ml.preprocess import load_dataset
        from ..ml.train import train_models
        dataset_path = data["dataset_path"]
        if not os.path.exists(dataset_path):
            return jsonify({"error": "Dataset file not found."}), 404
        dataset = load_dataset(dataset_path)
        summary = train_models(dataset)
        return jsonify(summary)

    @app.route("/health")
    def health():
        return jsonify({"status": "ok", "version": "1.0.0"})
