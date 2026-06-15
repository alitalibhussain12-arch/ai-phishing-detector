# PhishGuard AI Architecture

## Overview

PhishGuard AI is built as a modular Python package with a Flask frontend, REST API, machine learning training pipeline, and CLI.

## Components

- `app/`
  - `routes.py` handles UI and API request flows.
  - `analyzer.py` extracts features from email content and headers.
  - `models.py` stores analysis history in SQLite.
- `ml/`
  - `preprocess.py` loads datasets and builds training data.
  - `features.py` creates TF-IDF feature vectors.
  - `train.py` trains Naive Bayes, Logistic Regression, and Random Forest models.
  - `evaluate.py` computes accuracy, precision, recall, and F1 score.
- `cli/`
  - `commands.py` provides the `phishguard` command-line interface.
- `docs/`
  - Installation, usage, API documentation, and architecture design.

## Data flow

1. Raw email enters the system via UI, CLI, or API.
2. `analyzer.py` parses and scores content heuristics.
3. `train.py` selects the best model and stores it with `joblib`.
4. `routes.py` applies the model and persists outcomes in SQLite.

## Explainability

The system returns a confidence score and a list of reasons to explain why a message was flagged.
