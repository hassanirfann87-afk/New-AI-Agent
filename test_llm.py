# test_llm.py

from utlis.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "Tell me 5 skills required for an AI Engineer."
)

print(response.content)