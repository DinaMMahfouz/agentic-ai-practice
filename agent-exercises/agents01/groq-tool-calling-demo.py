import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from datetime import datetime
import json

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
print("GROQ key loaded:", bool(api_key))

llm = ChatOpenAI(
    model="openai/gpt-oss-20b",
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1",
)

#prompt = "add 1 and 4"
# response = client.responses.create(
#     model="openai/gpt-oss-20b",
#     input=prompt,
# )
# print(response.output_text)


@tool
def addnums(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b
@tool
def current_time() -> str:
    """Get the current time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

tools=[addnums, current_time]
prompt="add 1 and 4"
llm_withtools=llm.bind_tools(tools)
llm_withtools_response=llm_withtools.invoke(prompt)
print(json.dumps(llm_withtools_response.model_dump(), indent=2))