import os
from dataclasses import dataclass


@dataclass
class Settings:
    app_name: str = "ai-data-scientist"
    api_title: str = "AI Data Scientist API"
    api_version: str = "0.1.0"
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    mlflow_tracking_uri: str = os.getenv("MLFLOW_TRACKING_URI", "mlruns")
    postgres_url: str = os.getenv("POSTGRES_URL", "postgresql://postgres:postgres@localhost:5432/agent_ds")
    use_vector_store: bool = os.getenv("USE_VECTOR_STORE", "false").lower() == "true"


settings = Settings()
