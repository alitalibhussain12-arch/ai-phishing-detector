import csv
from pathlib import Path
from .features import sanitize_text


def load_dataset(csv_path: str) -> list[dict]:
    path = Path(csv_path)
    dataset = []
    with path.open(newline='', encoding='utf-8', errors='replace') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            dataset.append({
                "subject": sanitize_text(row.get("subject", "")),
                "body": sanitize_text(row.get("body", row.get("content", ""))),
                "label": int(row.get("label", 0))
            })
    return dataset


def build_training_data(dataset: list[dict]) -> tuple[list[str], list[int]]:
    texts = [f"{item['subject']} {item['body']}".strip() for item in dataset]
    labels = [item["label"] for item in dataset]
    return texts, labels
