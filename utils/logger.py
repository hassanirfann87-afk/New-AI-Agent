import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_llm(model_name: str = "gemini-1.5-flash", temperature: float = 0.0):
    """Initializes and returns the Google Gemini LLM instance."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY is missing from environment variables.")
    return ChatGoogleGenerativeAI(model=model_name, temperature=temperature, google_api_key=api_key)