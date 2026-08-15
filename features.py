from pydantic import BaseModel, Field


class FeatureEngineeringResult(BaseModel):
    original_columns: list[str] = Field(default_factory=list)
    engineered_columns: list[str] = Field(default_factory=list)
