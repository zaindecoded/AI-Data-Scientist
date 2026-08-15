from pydantic import BaseModel, Field


class AnalysisRequest(BaseModel):
    dataset_name: str = Field(...)
    target_column: str | None = None
    problem_type: str = Field(default="classification")
