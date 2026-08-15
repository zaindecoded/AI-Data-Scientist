from pydantic import BaseModel, Field


class OptimizationResult(BaseModel):
    method: str = Field(default="random_search")
    iterations: int = Field(default=25, ge=1)
