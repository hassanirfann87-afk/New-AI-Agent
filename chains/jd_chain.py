from utils.llm import get_llm
from prompts.jd_prompt import JD_PROMPT
from schemas.job_schema import JobSchema

def get_jd_chain():
    llm = get_llm(temperature=0.1)
    structured_output_llm = llm.with_structured_output(JobSchema)
    return JD_PROMPT | structured_output_llm