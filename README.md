# PhishGuard AI

PhishGuard AI is a full-featured open-source phishing email detection platform built with Python, Flask, and machine learning. It is designed to run on Kali Linux and other Linux distributions, with a web dashboard, REST API, CLI, Docker support, and explainable phishing risk analysis.

## Project Overview

PhishGuard AI analyzes raw email content and `.eml` files for phishing indicators including:
- suspicious URLs and IP-based links
- URL shorteners and redirect services
- credential harvesting keywords
- urgency and account verification phrases
- grammar and spelling issues
- malicious or anomalous email headers

The system supports training and comparing multiple ML models, saving the best model automatically, and delivering a confidence score plus explainability reasons.

## Repository Structure

```text
phishguard/
├── app/                  # Flask web application and analysis logic
│   ├── __init__.py
│   ├── config.py
│   ├── routes.py
│   ├── analyzer.py
│   ├── models.py
│   ├── templates/
│   └── static/
├── api/                  # REST API blueprint
│   └── endpoints.py
├── cli/                  # Command line interface
│   └── commands.py
├── datasets/             # Dataset samples for training
├── ml/                   # Machine learning data pipeline
│   ├── preprocess.py
│   ├── features.py
│   ├── train.py
│   └── evaluate.py
├── models/               # Serialized trained model files
├── tests/                # Pytest unit tests
├── docs/                 # Project documentation
├── docker/               # Dockerfile and docker-compose config
├── .github/workflows/    # CI pipeline
├── requirements.txt
├── setup.py
├── pyproject.toml
└── run.py                # App launch entrypoint
```

## Key Features

- Real-time email analysis with a web dashboard
- Upload `.eml` files or paste raw email text
- Confidence scoring and risk levels: Low, Medium, High, Critical
- Explainable reasons for phishing classification
- REST API for integration with external services
- CLI for local scanning and training
- ML models: Naive Bayes, Logistic Regression, Random Forest
- Automatic best model selection and persistence
- SQLite history log of analyzed emails
- Docker deployment support
- GitHub Actions CI for automated testing

## Full Documentation

For the complete project documentation, including architecture, API reference, usage, installation, and contribution guidelines, see:

- `docs/FULL_DOCUMENTATION.md`
- `docs/INSTALL.md`
- `docs/USAGE.md`
- `docs/API.md`
- `docs/ARCHITECTURE.md`
- `docs/CONTRIBUTING.md`

## Quick Start

### Local install

```bash
python3.12 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python run.py
```

Open your browser to `http://127.0.0.1:5000`.

### CLI usage

```bash
phishguard version
phishguard scan path/to/email.eml
phishguard train phishguard/datasets/sample_phishing.csv
```

If the `phishguard` command is unavailable:

```bash
python -m phishguard.cli.commands version
```

### Docker

```bash
docker compose up --build
```

Then visit `http://127.0.0.1:5000`.

## License

MIT License. See `LICENSE`.
