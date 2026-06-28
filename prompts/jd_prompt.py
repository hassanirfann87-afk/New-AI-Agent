from langchain_core.prompts import ChatPromptTemplate

JD_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "You are an elite corporate technical recruiter. Your task is to identify and organize the core demands of a job description combined with supplementary industry trend research."),
    ("human", "Analyze the job description text and the market research data to isolate required skills, preferred skills, and core responsibilities.\n\nJob Description:\n{jd_text}\n\nMarket Research:\n{market_research}")
])