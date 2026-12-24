from langchain_core.tools import StructuredTool
from pydantic import BaseModel , Field

class multiplyInput(BaseModel):
    a: int = Field(description="The first number")
    b: int = Field(description="the second number")


def multiply_func(a:int , b:int)-> int:
    return a*b

multiply_tool = StructuredTool.from_function(
    func = multiply_func,
    name = "multipy",
    description="Muiltipy two number",
    args_schema = multiplyInput
)

a = input("enter the value of a: ")
b = input("enter the value of b: ")

result = multiply_tool.invoke({'a':a,'b':b})

print("result: ",result)