from pydantic import BaseModel, Field


class ReportResult(BaseModel):
    title: str = Field(..., description="Report title")
    summary: str = Field(..., description="Stakeholder summary")
