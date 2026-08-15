from pydantic import BaseModel, Field


class ValidationResult(BaseModel):
    rows: int = Field(..., ge=0)
    columns: int = Field(..., ge=0)
    issues: list[str] = Field(default_factory=list)
