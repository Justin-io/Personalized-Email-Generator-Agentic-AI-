from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Personalized Email Generator"
    
    # API Keys (loaded from env)
    # PROXYCURL_API_KEY removed

    
    # LLM Configuration
    GOOGLE_API_KEY: Optional[str] = None
    OPENROUTER_API_KEY: Optional[str] = None
    OPENROUTER_BASE_URL: str = "https://openrouter.ai/api/v1"
    OPENROUTER_MODEL: str = "meta-llama/llama-3.2-3b-instruct:free" # Default to free tier
    
    # Local LLM Fallback (e.g. Ollama)
    LOCAL_LLM_BASE_URL: str = "http://localhost:11434/v1" 
    LOCAL_LLM_MODEL: str = "llama3"

    HF_TOKEN: Optional[str] = None # For pushing adapters
    
    # Paths
    MODEL_PATH: str = "models/llama-3-8b-bnb-4bit"
    ADAPTER_PATH: str = "models/adapters"
    
    class Config:
        env_file = ".env"

settings = Settings()
