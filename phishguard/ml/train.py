import joblib
from pathlib import Path
from sklearn.naive_bayes import ComplementNB
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from .features import build_feature_vector
from .preprocess import build_training_data
from .evaluate import evaluate_models

MODEL_DIR = Path(__file__).resolve().parents[1] / "models"
BEST_MODEL_FILE = MODEL_DIR / "best_model.joblib"
VECTORIZER_FILE = MODEL_DIR / "vectorizer.joblib"


def train_models(dataset: list[dict]) -> dict:
    texts, labels = build_training_data(dataset)
    vectorizer, X = build_feature_vector(texts)
    if len(labels) < 4:
        X_train, X_test, y_train, y_test = X, X, labels, labels
    else:
        unique_labels = set(labels)
        min_test_size = len(unique_labels)
        test_size = max(min_test_size, int(len(labels) * 0.2))
        if len(labels) - test_size < min_test_size:
            test_size = len(labels) - min_test_size
        X_train, X_test, y_train, y_test = train_test_split(
            X,
            labels,
            test_size=test_size,
            random_state=42,
            stratify=labels,
        )
    candidates = {
        "Naive Bayes": ComplementNB(),
        "Logistic Regression": LogisticRegression(max_iter=1000, solver="lbfgs"),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
    }
    results = {}
    for name, model in candidates.items():
        model.fit(X_train, y_train)
        results[name] = evaluate_models(model, X_test, y_test)
    best_name = max(results, key=lambda name: results[name]["accuracy"])
    best_model = candidates[best_name]
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_model, BEST_MODEL_FILE)
    joblib.dump(vectorizer, VECTORIZER_FILE)
    return {
        "best_model": best_name,
        "metrics": results,
        "model_path": str(BEST_MODEL_FILE),
        "vectorizer_path": str(VECTORIZER_FILE)
    }


def load_saved_model() -> tuple[object, object] | tuple[None, None]:
    if BEST_MODEL_FILE.exists() and VECTORIZER_FILE.exists():
        model = joblib.load(BEST_MODEL_FILE)
        vectorizer = joblib.load(VECTORIZER_FILE)
        return model, vectorizer
    return None, None
