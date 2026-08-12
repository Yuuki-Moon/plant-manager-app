import os


def get_settings() -> dict:
    return {
        "host": os.getenv("HOST", "0.0.0.0"),
        "port": int(os.getenv("PORT", "8080")),
        "title": os.getenv("APP_TITLE", "Plant Manager"),
        "reload": os.getenv("APP_RELOAD", "false").lower() == "true",
        "storage_secret": os.getenv("STORAGE_SECRET"),
        "favicon": "🌱",
        "database_url": os.getenv("DATABASE_URL", "sqlite:///plant_manager.db"),
    }
