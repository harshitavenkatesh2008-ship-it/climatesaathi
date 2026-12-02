from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[1] / ".env",
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",
        hide_input_in_errors=True,
    )

    database_url: str = ""
    llm_provider: str = "gemini"
    gemini_api_key: str = ""
    groq_api_key: str = ""
    sarvam_api_key: str = ""
    weather_mode: str = "replay"
    frontend_url: str = ""


settings = Settings()
