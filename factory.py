from __future__ import annotations

from app.llm.base import BaseLLMClient
from app.llm.providers.openai import OpenAIProvider


class LLMFactory:
    def __init__(self, provider: str = "openai", model_name: str = "gpt-4o-mini"):
        self.provider = provider
        self.model_name = model_name

    def create(self) -> BaseLLMClient:
        if self.provider == "openai":
            return OpenAIProvider(model_name=self.model_name)
        return BaseLLMClient(model_name=self.model_name)
