from pydantic import BaseModel, Field


class EDAResult(BaseModel):
    rows: int = Field(..., ge=0)
    columns: int = Field(..., ge=0)
    missing_values: dict[str, int] = Field(default_factory=dict)
