# PhishGuard AI Full Documentation

## Overview

PhishGuard AI is a phishing email detection system that combines heuristic analysis and machine learning to classify email messages as `PHISHING` or `SAFE`. The platform includes a Flask web interface, REST API, command-line tooling, SQLite persistence, Docker deployment, and model training capabilities.

This project is designed to run on Kali Linux and other Linux environments, while still being portable to Windows and macOS.

---

## Features

### Email Content Analysis

- Suspicious URL detection
- IP-address-based URL detection
- URL shortener detection
- Urgency keyword detection
- Credential harvesting phrase detection
- Grammar and spelling issue analysis
- Header inspection and sender reputation cues
- Explainable AI output with reasons for classification

### Machine Learning

- Train multiple models on labeled phishing/legitimate datasets
- Implemented models:
  - Naive Bayes
  - Logistic Regression
  - Random Forest
- Compare model accuracy and performance
- Save the best model automatically using `joblib`

### Web Dashboard

- Upload `.eml` files securely
- Paste raw email content manually
- View classification results and confidence scores
- View risk level and explanation reasons
- Browse detection history stored in SQLite

### REST API

- `POST /api/analyze` to classify raw email content
- `POST /api/train` to trigger model training from a dataset
- `GET /api/health` to check service status

### CLI

- `phishguard scan email.eml`
- `phishguard train dataset.csv`
- `phishguard version`

### Security and Hardening

- Input validation for API and file uploads
- Secure `.eml` upload handling
- SQL persistence with parameterized inserts and SQLite storage
- Error handling through Flask and API responses
- No hardcoded secrets; secret keys can be provided via `PHISHGUARD_SECRET_KEY`

---

## Repository Structure

```text
phishguard/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── routes.py
│   ├── analyzer.py
│   ├── models.py
│   ├── templates/
│   └── static/
├── api/
│   └── endpoints.py
├── cli/
│   └── commands.py
├── datasets/
├── ml/
│   ├── preprocess.py
│   ├── features.py
│   ├── train.py
│   └── evaluate.py
├── models/
├── tests/
├── docs/
├── docker/
├── .github/workflows/
├── requirements.txt
├── setup.py
├── pyproject.toml
└── run.py
```

### Important files and directories

- `run.py` — launches the Flask app
- `phishguard/app/routes.py` — web routes, upload handling, and API hooks
- `phishguard/app/analyzer.py` — email parsing and heuristics
- `phishguard/app/models.py` — SQLite history persistence
- `phishguard/ml/train.py` — model training and persistence
- `phishguard/api/endpoints.py` — API blueprint registration
- `phishguard/cli/commands.py` — CLI command implementation
- `docker/` — Docker build and compose files
- `tests/` — pytest unit tests

---

## Architecture Diagram

```mermaid
flowchart LR
    User[User / Admin] -->|Web| Web[Flask Dashboard]
    User -->|API| API[REST API]
    User -->|CLI| CLI[Command Line Interface]
    Web --> App[App Routes]
    API --> App
    CLI --> CLIHandler[CLI Commands]
    App --> Analyzer[Analyzer]
    Analyzer --> MLFeature[Feature Extraction]
    MLFeature --> Model[Trained Model]
    Model --> Joblib[Model Persistence]
    App --> DB[SQLite History]
    MLFeature --> Dataset[Dataset CSV]
    Dataset --> Train[Training Pipeline]
    Train --> Model
```

---

## Installation

### Kali Linux

```bash
sudo apt update
sudo apt install -y python3.12 python3.12-venv python3-pip git
git clone https://github.com/example/phishguard-ai.git
cd "phishguard-ai"
python3.12 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Windows

```powershell
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Optional Docker

```bash
docker compose up --build
```

---

## Usage

### Web Dashboard

1. Start the app:

```bash
python run.py
```

2. Open your browser to:

```text
http://127.0.0.1:5000
```

3. Upload a `.eml` file or paste raw email text.

### CLI

```bash
phishguard version
phishguard scan path/to/email.eml
phishguard train phishguard/datasets/sample_phishing.csv
```

If the CLI entrypoint is not installed, run directly:

```bash
python -m phishguard.cli.commands version
```

### REST API

#### POST /api/analyze

Request:

```bash
curl -X POST http://127.0.0.1:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"email":"Subject: Test\nFrom: test@example.com\n\nPlease verify your account."}'
```

Response:

```json
{
  "result": "PHISHING",
  "score": 0.87,
  "risk_level": "High",
  "reasons": ["Urgency language detected", "Suspicious URLs detected: 1"],
  "subject": "Test",
  "sender": "test@example.com"
}
```

#### POST /api/train

Request:

```bash
curl -X POST http://127.0.0.1:5000/api/train \
  -H "Content-Type: application/json" \
  -d '{"dataset_path":"/path/to/dataset.csv"}'
```

Response:

```json
{
  "best_model": "Random Forest",
  "metrics": {
    "Naive Bayes": {"accuracy": 0.85, "precision": 0.8, "recall": 0.9, "f1_score": 0.85},
    "Logistic Regression": {"accuracy": 0.9, "precision": 0.9, "recall": 0.9, "f1_score": 0.9},
    "Random Forest": {"accuracy": 0.92, "precision": 0.92, "recall": 0.92, "f1_score": 0.92}
  },
  "model_path": "phishguard/models/best_model.joblib",
  "vectorizer_path": "phishguard/models/vectorizer.joblib"
}
```

#### GET /api/health

```bash
curl http://127.0.0.1:5000/api/health
```

Response:

```json
{
  "status": "ok",
  "version": "1.0.0"
}
```

---

## Dataset Format

Training datasets should be provided as CSV files with the following columns:

- `subject` — email subject text
- `body` — email body or content text
- `label` — integer label: `1` for phishing, `0` for safe

Example:

```csv
subject,body,label
"Urgent account notice","Your account has been suspended. Click http://bit.ly/verify now to restore access.",1
"Weekly newsletter","Hello valued user, check out our new blog update and community news.",0
```

---

## Machine Learning Pipeline

1. `phishguard/ml/preprocess.py` reads CSV datasets and applies text sanitization.
2. `phishguard/ml/features.py` builds TF-IDF feature vectors.
3. `phishguard/ml/train.py` trains candidate models and selects the best performing one.
4. `joblib` stores the best model and vectorizer in `phishguard/models/`.

### Models

- `Naive Bayes` — fast baseline classifier for sparse text data
- `Logistic Regression` — robust binary classifier with probability estimates
- `Random Forest` — ensemble tree model for strong generalization

---

## Explainability and Output

When an email is analyzed, PhishGuard AI returns:

- `result` — `PHISHING` or `SAFE`
- `score` — confidence score between `0` and `1`
- `risk_level` — `Low`, `Medium`, `High`, or `Critical`
- `reasons` — list of detection rules triggered
- `subject` and `sender` from the parsed message

The dashboard also displays human-readable reasons for why the email was flagged.

---

## Security Considerations

- Only `.eml` uploads are permitted.
- Uploaded filenames are validated and processed securely.
- Sensitive application settings may be configured with environment variables.
- The application uses an in-memory SQLite database by default for session history.
- Production deployments should set `PHISHGUARD_SECRET_KEY` externally.

### Environment variables

- `PHISHGUARD_SECRET_KEY` — Flask secret key for session security
- `PHISHGUARD_RATE_LIMIT` — optional rate limit value

---

## Testing and CI

This project includes unit tests and automated CI.

### Run tests locally

```bash
pytest --cov=phishguard phishguard/tests/
```

### GitHub Actions

A workflow is configured in `.github/workflows/ci.yml` to run tests on push and pull requests.

---

## Docker Deployment

From the root repository:

```bash
docker compose up --build
```

The dashboard will be available at `http://127.0.0.1:5000`.

### Dockerfile

- Base image: `python:3.12-slim`
- Installs dependencies from `requirements.txt`
- Copies project files into `/app`
- Exposes port `5000`

### docker-compose.yml

Defines a single service `phishguard` with port mapping and source code volume mount.

---

## Contribution Guide

1. Fork the repository.
2. Create a dedicated feature branch.
3. Add or update tests for new functionality.
4. Submit a pull request with a clear summary.

### Coding standards

- Follow PEP 8 and Python best practices
- Keep functions small and readable
- Include docstrings for public functions
- Avoid hardcoded secrets and sensitive data

---

## Versioning and Releases

Current version: `v1.0.0`

Use semantic versioning for future releases.

---

## FAQ

### How do I run the dashboard?

Run `python run.py` and browse to `http://127.0.0.1:5000`.

### How do I train new models?

Use `phishguard train path/to/dataset.csv` or the REST API `POST /api/train`.

### Where are models saved?

Serialized model files are stored in `phishguard/models/best_model.joblib` and `phishguard/models/vectorizer.joblib`.

---

## Contact and Support

Open issues on the project repository for bug reports, feature requests, or assistance.
