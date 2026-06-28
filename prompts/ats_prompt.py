from langchain_core.prompts import ChatPromptTemplate

ATS_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "You are an automated Applicant Tracking System algorithm. Evaluate the candidate against the explicit demands of the job post without bias."),
    ("human", "Compare the extracted candidate resume profile against the job description data. Calculate an objective score out of 100 and output the exact skill gaps.\n\nResume Profile:\n{resume_data}\n\nJob Requirements:\n{job_data}")
])