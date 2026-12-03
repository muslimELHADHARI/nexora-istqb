import os


class Config:
    """Application configuration loaded from environment variables."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "nexora-lab-v1-default-secret")
    DB_HOST = os.environ.get("DB_HOST", "nexora-db")
    DB_PORT = int(os.environ.get("DB_PORT", "5432"))
    DB_NAME = os.environ.get("DB_NAME", "nexora_portal")
    DB_USER = os.environ.get("DB_USER", "nexora_app")
    DB_PASSWORD = os.environ.get("DB_PASSWORD", "nexora_app_runtime_pass_2026")
    SESSION_COOKIE_NAME = "nexora_session"
    SESSION_TTL_HOURS = 8
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER", "/app/uploads")
