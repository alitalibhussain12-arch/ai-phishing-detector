import json
from phishguard.app import create_app
from phishguard.app.models import DB_FILE
from pathlib import Path


def test_index_and_history_pages_return_ok():
    app = create_app()
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    response = client.get("/history")
    assert response.status_code == 200


def test_health_endpoint_is_ok():
    app = create_app()
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.get_json()
    assert payload["status"] == "ok"


def test_api_analyze_returns_result():
    app = create_app()
    client = app.test_client()
    payload = {"email": "Subject: Test\nFrom: test@example.com\n\nPlease verify your account."}
    response = client.post("/api/analyze", json=payload)
    assert response.status_code == 200
    data = response.get_json()
    assert "result" in data
    assert "score" in data


def test_api_train_endpoint_returns_summary(tmp_path):
    app = create_app()
    client = app.test_client()
    dataset_path = tmp_path / "train.csv"
    dataset_path.write_text("subject,body,label\nHi,Hello world,0\nPhish,Click here,1\nAccount,Verify account,1\nNews,Monthly update,0\n")
    response = client.post("/api/train", json={"dataset_path": str(dataset_path)})
    assert response.status_code == 200
    data = response.get_json()
    assert "best_model" in data
    assert data["best_model"] in ["Naive Bayes", "Logistic Regression", "Random Forest"]


def test_index_post_email_content_returns_analysis():
    app = create_app()
    client = app.test_client()
    response = client.post("/", data={"email_content": "Subject: Note\nFrom: note@example.com\n\nHello"})
    assert response.status_code == 200
    assert b"Analysis Result" in response.data


def test_history_page_records_are_listed(tmp_path, monkeypatch):
    temp_db = tmp_path / "test_history_history.db"
    monkeypatch.setattr("phishguard.app.models.DB_FILE", temp_db)
    app = create_app()
    client = app.test_client()
    client.post("/api/analyze", json={"email": "Subject: Hello\nFrom: user@example.com\n\nHello"})
    response = client.get("/history")
    assert response.status_code == 200
    assert b"user@example.com" in response.data
