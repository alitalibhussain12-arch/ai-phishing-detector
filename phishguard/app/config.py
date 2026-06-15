import os

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("PHISHGUARD_SECRET_KEY") or os.urandom(24)
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(basedir, "..", "uploads")
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
    RATE_LIMIT = int(os.environ.get("PHISHGUARD_RATE_LIMIT", 100))
    ALLOWED_EXTENSIONS = {"eml"}
    DEBUG = False
