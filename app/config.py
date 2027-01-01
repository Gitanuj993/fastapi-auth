from pydantic_settings import BaseSettings, SettingConfigDict

class Settings(BaseSettings) :

    model_config = SettingConfigDict(
        env_file=".env",
        extra="ignore",
        case_sensitive=False,
    )

    database_url : str = None
    jwt_secret_key : str = None
    jwt_algorithm : str = "HS256"

    access_token_expire_minutes : int = 60

def get_settings() -> Settings :
    return Settings