# Usage Examples

## Web Dashboard

1. Start the server:

```bash
python run.py
```

2. Open `http://127.0.0.1:5000` in your browser.
3. Upload a `.eml` file or paste email content.

## CLI

Scan an email file:

```bash
phishguard scan email.eml
```

Train a dataset:

```bash
phishguard train datasets/sample_phishing.csv
```

Print version information:

```bash
phishguard version
```

## Docker

```bash
docker compose up --build
```

## API

```bash
curl -X POST http://127.0.0.1:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"email": "Raw email body here."}'
```
