import os
from dotenv import load_dotenv

load_dotenv()

# Required for local demo: SECRET_KEY (sessions in Phase 2+).
# Optional until auth: ADMIN_PASSWORD or ADMIN_PASSWORD_HASH.


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")


class Dev(Config):
    """Local development defaults."""

    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config = {
    "development": Dev,
    "production": ProductionConfig,
    "default": Dev,
}