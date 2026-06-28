from langchain_community.tools import DuckDuckGoSearchRun
from chains.recommendation_chain import get_recommendation_chain

class RecommendationAgent:
    def __init__(self):
        self.search_tool = DuckDuckGoSearchRun()
        self.chain = get_recommendation_chain()

    def process(self, missing_skills: list):
        if not missing_skills:
            return "Excellent match! No immediate missing skills detected to generate an execution roadmap."
            
        query_skills = ", ".join(missing_skills[:3])
        search_results = self.search_tool.invoke(f"Official documentation roadmap learning paths for {query_skills}")
        
        response = self.chain.invoke({
            "missing_skills": str(missing_skills),
            "search_results": search_results
        })
        return response.content