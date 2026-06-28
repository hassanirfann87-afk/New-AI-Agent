from pydantic import BaseModel, Field
from typing import List

class ResumeSchema(BaseModel):
    skills: List[str] = Field(description="List of technical, analytical, and soft skills.")
    experience: List[str] = Field(description="Summary of past professional roles and timelines.")
    education: List[str] = Field(description="Degrees, certifications, and academic history.")
    projects: List[str] = Field(description="Key technical or professional projects mentioned.")