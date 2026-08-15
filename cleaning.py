from pydantic import BaseModel, Field


class CleaningResult(BaseModel):
    rows_before: int = Field(..., ge=0)
    rows_after: int = Field(..., ge=0)
    removed_duplicates: int = Field(..., ge=0)
