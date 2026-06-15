# Installation Guide for Kali Linux

## Prerequisites

- Kali Linux with Python 3.12+ installed
- `pip` and `git`
- Docker and Docker Compose if using container deployment

## Local setup

```bash
sudo apt update
sudo apt install -y python3.12 python3.12-venv python3-pip git
git clone https://github.com/example/phishguard-ai.git
cd phishguard-ai
python3.12 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running locally

```bash
python run.py
```

Open `http://127.0.0.1:5000` in your browser.

## Docker setup

```bash
docker compose up --build
```

The web dashboard will be available on port `5000`.
