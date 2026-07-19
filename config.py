# changed from main branch and pushing to remote repo
from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


# testing from the test branch to commit to bitbucket for the firsttime...updating based on comments
# checking about manual merge by doing chnages to main branch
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
            print("[DB] Using PostgreSQL database")
        else:
            self.database_url = self.sqlite_url
            print("[DB] Using SQLite database (development)")
        return self

    secret_key: SecretStr

    algorithm: str = "HS256"  # this is standard for jwt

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

    # Gap #18 — CORS: comma-separated list of allowed origins.
    # In .env set:  CORS_ORIGINS=["http://localhost:3000","http://localhost:8001"]
    # Pydantic-settings parses the JSON array automatically.
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:8001"]

    # Sentry error monitoring DSN (leave empty to disable)
    sentry_dsn: str = ""


settings = Settings()  # this loads from .env file
