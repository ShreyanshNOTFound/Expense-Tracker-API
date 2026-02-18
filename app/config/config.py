# importing modules and files
from pydantic_settings import BaseSettings, SettingsConfigDict


# a pydantic model for initializing environment variables as attributes
class Settings(BaseSettings):
    database_hostname: str
    database_port: str
    database_password: str
    database_name: str
    database_username: str
    secret_key: str
    algorithm: str
    access_token_expiry_minutes: int
    api_version: str
    api_description: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# initializing the setting obj
settings = Settings()
