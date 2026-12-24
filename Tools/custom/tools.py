from langchain.tools import tool
@tool
def muiltply(a:int, b:int) -> int:
    """multiply the two number"""
    return a*b

a = input("enter a's value: ")
b = input("enter b's value: ")

result = muiltply.invoke({'a':a,'b':b})
print(result)
 
 