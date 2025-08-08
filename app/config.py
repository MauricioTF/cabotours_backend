from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    RECAPTCHA_SECRET_KEY: str
    SENDGRID_API_KEY: str
    EMAIL_FROM: str
    EMAIL_TO: str

    class Config:
        env_file = ".env"

settings = Settings()
