from flask import Blueprint, request, jsonify
from ..app.routes import analyze_email_content
import os

api = Blueprint("api", __name__, url_prefix="/api")


@api.route("/analyze", methods=["POST"])
def analyze():
    payload = request.get_json(force=True, silent=True)
    if not payload or "email" not in payload:
        return jsonify({"error": "Missing email payload."}), 400
    return jsonify(analyze_email_content(payload["email"]))


@api.route("/train", methods=["POST"])
def train():
    payload = request.get_json(force=True, silent=True)
    if not payload or "dataset_path" not in payload:
        return jsonify({"error": "Missing dataset_path payload."}), 400
    dataset_path = payload["dataset_path"]
    if not os.path.exists(dataset_path):
        return jsonify({"error": "Dataset file not found."}), 404
    from ..ml.preprocess import load_dataset
    from ..ml.train import train_models

    dataset = load_dataset(dataset_path)
    summary = train_models(dataset)
    return jsonify(summary)


@api.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "version": "1.0.0"})


def register_api(app):
    app.register_blueprint(api)
