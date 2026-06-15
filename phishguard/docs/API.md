# PhishGuard AI API Documentation

## POST /api/analyze

Analyze raw email text and return classification results.

### Request

```json
{
  "email": "Raw email content or .eml text"
}
```

### Response

```json
{
  "result": "PHISHING",
  "score": 0.87,
  "risk_level": "High",
  "reasons": ["Urgency language detected", "Suspicious URLs detected: 1"],
  "subject": "...",
  "sender": "..."
}
```

## POST /api/train

Trigger model training from a dataset CSV file.

### Request

```json
{
  "dataset_path": "/path/to/dataset.csv"
}
```

### Response

```json
{
  "best_model": "Random Forest",
  "metrics": { ... },
  "model_path": "...",
  "vectorizer_path": "..."
}
```

## GET /api/health

Returns service health status.

### Response

```json
{
  "status": "ok",
  "version": "1.0.0"
}
```
