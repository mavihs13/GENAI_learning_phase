from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
import requests

load_dotenv()

@tool
def multiply(a:int, b:int) -> int:
    """Multiply two integers together."""
    return a * b


llm = ChatGroq(
    model="openai/gpt-oss-20b",
)

llm_with_tool = llm.bind_tools([multiply])

print(llm_with_tool)


result = multiply.invoke({"a": 6, "b": 7})
print(multiply.name)
print(multiply.args)
print(multiply.description)


