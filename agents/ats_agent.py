from utils.llm import get_llm
from prompts.ats_prompt import ATS_PROMPT
from schemas.report_schema import ATSSchema

class ATSAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0.0)
        self.structured_llm = self.llm.with_structured_output(ATSSchema)
        self.chain = ATS_PROMPT | self.structured_llm

    def process(self, resume_data: dict, job_data: dict):
        return self.chain.invoke({
            "resume_data": str(resume_data),
            "job_data": str(job_data)
        })