from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Inventory Management System"
    app_version: str = "1.0.0"
    database_url: str = "sqlite:///./inventory.db"
    
    class Config:
        env_file = ".env"

settings = Settings()