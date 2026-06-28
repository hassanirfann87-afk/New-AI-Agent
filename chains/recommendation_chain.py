from utils.llm import get_llm
from prompts.recommendation_prompt import RECOMMENDATION_PROMPT

def get_recommendation_chain():
    llm = get_llm(temperature=0.4)
    return RECOMMENDATION_PROMPT | llm