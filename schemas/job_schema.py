from pydantic import BaseModel, Field
from typing import List

class JobSchema(BaseModel):
    required_skills: List[str] = Field(description="Core non-negotiable skills for the position.")
    preferred_skills: List[str] = Field(description="Nice to have or bonus technical stack items.")
    responsibilities: List[str] = Field(description="Primary duties and operational demands of the role.")