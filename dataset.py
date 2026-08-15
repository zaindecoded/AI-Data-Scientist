from pydantic import BaseModel, Field
from typing import Optional


class DatasetUpload(BaseModel):
    filename: str = Field(..., description="Original file name")
    file_type: str = Field(..., description="Dataset file type")
    description: Optional[str] = None
