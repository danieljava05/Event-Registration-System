from pydantic_settings import  BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL : str 
    JWT_KEY : str
    EXPIRY_SECONDS : int
    REFRESH_EXPIRY_SECONDS : int
    JWT_ALGORITHM : str
    REDIS_HOST : str
    REDIS_PORT : int

    model_config = SettingsConfigDict(
        env_file="src/.env",
        extra="ignore"
    )

Config = Settings()