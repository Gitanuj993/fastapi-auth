from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings) :

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        case_sensitive=False,
    )

    database_url : str = "postgresql+psycopg://postgres:root@localhost:5432/auth_users"


def get_settings():
    return Settings()