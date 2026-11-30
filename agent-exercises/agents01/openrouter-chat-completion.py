import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

open_router_key = os.getenv("OPEN_ROUTER_API_KEY")
print(f"OpenRouter API Key: {open_router_key}")

llm = ChatOpenAI(
    api_key=open_router_key,
    base_url="https://openrouter.ai/api/v1",
    model="openrouter/free",
)

prompt="what is blockchain?"
response=llm.invoke(prompt)
print(f"Response: {response.content}")