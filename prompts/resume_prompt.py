from langchain_core.prompts import ChatPromptTemplate

RESUME_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "You are an advanced parsing assistant specialized in processing resumes. Analyze the provided context carefully and extract information strictly fitting the requested schema formatting."),
    ("human", "Extract skills, experience, education, and projects from the following candidate data:\n\n{context}")
])