from pydantic import BaseModel, Field


class ExplainabilityResult(BaseModel):
    top_features: list[str] = Field(default_factory=list)
