from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # Environment selector: "development" or "production"
    environment: str = "development"

    # Individual DB URLs
    sqlite_url: str = ""
    postgres_url: str = ""

    # This is what the rest of the app uses — auto-set below
    database_url: str = ""

    @model_validator(mode="after")
    def set_database_url(self) -> "Settings":
        if self.environment == "production":
            self.database_url = self.postgres_url
            print("🐘 Using PostgreSQL database")
        else:
            self.database_url = self.sqlite_url
            print("🗄️  Using SQLite database (development)")
        return self

    secret_key: SecretStr

    algorithm: str = "HS256"

    access_token_expire_minutes: int = 60

    users_per_page: int = 10

    wish_per_page: int = 5

    max_upload_size_bytes: int = 5 * 1024 * 1024  # 5 MB

    reset_token_expire_minutes: int = 60

    # email configuration settings:
    mail_server: str = "localhost"
    mail_port: int = 587
    mail_username: str = ""
    mail_password: SecretStr = SecretStr("")
    mail_from: str = "contactus@advaitam.com"
    mail_use_tls: bool = True

    frontend_url: str = "http://localhost:8001"


settings = Settings()  # this loads from .env file
