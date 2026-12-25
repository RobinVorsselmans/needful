"""Instellingen uit omgevingsvariabelen of uit .env (sjabloon: .env.example)."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# src/needful/settings.py → twee mappen hoger ligt de projectroot (met pyproject.toml en .env)
ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    # .env van de projectroot, niet uit de map waar je de app start (anders is de sleutel stil
    # weg). Omgevingsvariabelen gaan voor, zoals in Docker (env_file in docker-compose.yml).
    # extra="ignore": .env bevat ook variabelen die de code (nog) niet leest, zoals DATABASE_URL
    model_config = SettingsConfigDict(env_file=ROOT / ".env", extra="ignore")

    openrouter_api_key: str = ""
    openrouter_model: str = "anthropic/claude-haiku-5.5"
