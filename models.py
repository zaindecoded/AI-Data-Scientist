from pydantic import BaseModel, Field


class ModelSummary(BaseModel):
    model_name: str = Field(..., description="Name of the selected model")
    problem_type: str = Field(default="classification", description="ML task")
    status: str = Field(default="trained")
