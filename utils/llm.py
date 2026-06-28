import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(
    model_name: str = "openai/gpt-oss-120b",
    temperature: float = 0.0
):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing from environment variables."
        )

    return ChatGroq(
        model=model_name,
        temperature=temperature,
        api_key=api_key
    )