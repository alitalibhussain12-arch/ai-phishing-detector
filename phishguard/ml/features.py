import re
from sklearn.feature_extraction.text import TfidfVectorizer


def build_feature_vector(corpus: list[str]) -> tuple[TfidfVectorizer, object]:
    vectorizer = TfidfVectorizer(max_features=2500, stop_words="english")
    matrix = vectorizer.fit_transform(corpus)
    return vectorizer, matrix


def create_email_corpus(dataset: list[dict]) -> list[str]:
    return [f"{item['subject']} {item['body']}" for item in dataset]


def sanitize_text(raw_text: str) -> str:
    text = re.sub(r"\s+", " ", raw_text).strip()
    return text.lower()
