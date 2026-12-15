from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever(
    top_k_search=2,
    k=2
)
query = input("Enter a query to search Wikipedia: ")

docs = retriever.invoke(query)

for i , doc in enumerate(docs):
    print(f"\nDocument {i+1}:")
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)