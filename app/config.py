import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "ecommerce_ai")


settings = Settings()


def validate_settings():
    missing = []

    if not settings.GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")

    if not settings.DB_USER:
        missing.append("DB_USER")

    if settings.DB_PASSWORD is None:
        missing.append("DB_PASSWORD")

    if not settings.DB_NAME:
        missing.append("DB_NAME")

    if missing:
        raise EnvironmentError(
            "Faltan variables en el archivo .env: " + ", ".join(missing)
        )