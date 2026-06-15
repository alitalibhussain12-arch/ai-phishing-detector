import json
import os
import tempfile
from phishguard.app import create_app


def test_health_endpoint():
    app = create_app()
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"


def test_analyze_endpoint_rejects_missing_payload():
    app = create_app()
    client = app.test_client()
    response = client.post("/api/analyze", json={})
    assert response.status_code == 400


def test_train_endpoint_requires_dataset(tmp_path):
    app = create_app()
    client = app.test_client()
    response = client.post("/api/train", json={"dataset_path": str(tmp_path / "missing.csv")})
    assert response.status_code == 404
