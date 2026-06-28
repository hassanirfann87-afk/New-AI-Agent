from langchain_community.tools import DuckDuckGoSearchRun
from chains.jd_chain import get_jd_chain
from utils.llm import get_llm

class JobAgent:
    def __init__(self):
        self.search_tool = DuckDuckGoSearchRun()
        self.chain = get_jd_chain()
        self.llm = get_llm()

    def process(self, jd_text: str, vector_store=None):
        # Extract title keywords to prevent broad search tool clutter
        title_response = self.llm.invoke(f"Extract just the primary job title from this text in 3 words or less: {jd_text}")
        job_title = title_response.content.strip()
        
        # Execute DuckDuckGo Web Search
        search_query = f"Core trending technologies and documentation skills required for {job_title}"
        market_research = self.search_tool.invoke(search_query)
        
        structured_jd = self.chain.invoke({
            "jd_text": jd_text,
            "market_research": market_research
        })
        
        # Filter available skills against the text chunks inside our FAISS database if present
        available_skills = []
        if vector_store:
            for skill in structured_jd.required_skills:
                results = vector_store.similarity_search_with_score(skill, k=1)
                if results and results[0][1] < 1.2:  # Similarity threshold matching criteria
                    available_skills.append(skill)
                    
        return structured_jd, available_skills