from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    network_interface: str = "eth0"
    capture_filter: str = "ip"
    
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "llama3.2:3b"
    
    lancedb_path: str = "./data/sentinel_db"
    
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    discord_webhook_url: Optional[str] = None
    telegram_bot_token: Optional[str] = None
    telegram_chat_id: Optional[str] = None
    email_smtp_server: Optional[str] = None
    email_smtp_port: int = 587
    email_from: Optional[str] = None
    email_to: Optional[str] = None
    email_password: Optional[str] = None
    
    suspicious_packet_threshold: int = 100
    alert_cooldown_seconds: int = 300
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
