from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    app_name: str = "Personal AI Time Manager"
    api_host: str = "127.0.0.1"
    api_port: int = 8000
    database_path: str = "time_manager.db"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.5-flash-lite"

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def resolved_db_path(self) -> Path:
        db_path = Path(self.database_path)
        if db_path.is_absolute():
            return db_path
        return PROJECT_ROOT / db_path

    @property
    def database_url(self) -> str:
        # Later, swap this to "postgresql+psycopg://..." without touching any repo code
        return f"sqlite:///{self.resolved_db_path}"


settings = Settings()