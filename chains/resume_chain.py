from utils.llm import get_llm
from prompts.resume_prompt import RESUME_PROMPT
from schemas.resume_schema import ResumeSchema

def get_resume_chain():
    llm = get_llm(temperature=0.0)
    structured_output_llm = llm.with_structured_output(ResumeSchema)
    return RESUME_PROMPT | structured_output_llm