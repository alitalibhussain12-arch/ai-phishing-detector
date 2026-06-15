import os
from phishguard.ml.preprocess import load_dataset, build_training_data
from phishguard.ml.train import train_models, BEST_MODEL_FILE, VECTORIZER_FILE


def test_load_dataset_reads_csv(tmp_path):
    sample = tmp_path / "sample.csv"
    sample.write_text("subject,body,label\nHello,This is safe,0\n")
    dataset = load_dataset(str(sample))
    assert dataset[0]["label"] == 0


def test_train_models_saves_best_model(tmp_path, monkeypatch):
    data = [
        {"subject": "safe", "body": "hello world", "label": 0},
        {"subject": "phish", "body": "click link now", "label": 1},
        {"subject": "account", "body": "verify your account", "label": 1},
        {"subject": "news", "body": "monthly newsletter update", "label": 0}
    ]
    result = train_models(data)
    assert "best_model" in result
    assert BEST_MODEL_FILE.exists() and VECTORIZER_FILE.exists()
