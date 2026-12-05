from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

class Settings(BaseSettings) : 
    model_config = SettingsConfigDict(
        env_file_encoding="utf-8",
        env_file=".env"
    )
    database_url : SecretStr
    session_age : int
    environment : str
    secret_key : SecretStr 
    algorithm : str
    frontend_url : str
    
settings = Settings()