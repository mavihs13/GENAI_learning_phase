from langchain_community.tools import DuckDuckGoSearchRun

search = DuckDuckGoSearchRun()

query = input("What do you want to search?:\n")
result = search.run(query)
print("\nSearch result:")
print(result)