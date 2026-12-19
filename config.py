from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "CPLACE.MARKET"
    app_env: str = "development"
    debug: bool = True
    api_v1_prefix: str = "/api/v1"
    database_url: str = "sqlite:///./cplace_market_dev.db"
    dev_api_key: str = "local-development-key-change-me"
    payment_mode: str = "mock"
    nexa_base_url: str = ""
    nexa_api_key: str = ""
    nexa_timeout_seconds: float = 10.0
    currency_default: str = "KES"
    webhook_secret: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
