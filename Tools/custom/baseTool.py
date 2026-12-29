from langchain.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(description="the first number")
    b: int = Field(description="the second number")

class MultiplyTool(BaseTool):
    name: str = "Multiply"
    description: str = "multiply two number"

    args_schema: Type[BaseModel] = MultiplyInput

    def _run(self,a:int , b:int)->int:
        return a*b

multiply_tool = MultiplyTool()

a = input("enter the value of a: ")
b = input("enter the value of b: ")

result = multiply_tool.invoke({'a':a,'b':b})

print("ans: ", result)