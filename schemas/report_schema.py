from pydantic import BaseModel, Field
from typing import List

class ATSSchema(BaseModel):
    score: int = Field(description="Overall ATS match percentage rating from 0 to 100.")
    matched_skills: List[str] = Field(description="Skills that match perfectly with the job profile.")
    missing_skills: List[str] = Field(description="Key criteria from the job profile missing in the resume.")