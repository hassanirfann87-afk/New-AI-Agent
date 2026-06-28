from langchain_core.prompts import ChatPromptTemplate

RECOMMENDATION_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "You are a senior tech career coach. Provide an actionable learning path and optimization steps based on targeted market research."),
    ("human", "Generate a structured skill acceleration roadmap based on the missing criteria and the web search results provided.\n\nMissing Skills:\n{missing_skills}\n\nWeb Search Reference:\n{search_results}")
])