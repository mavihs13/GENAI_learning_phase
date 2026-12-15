from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

documents = [
    Document(
        page_content="""
        Python is a high-level programming language widely used
        in artificial intelligence, machine learning, data science,
        and automation. Its simple syntax makes it beginner-friendly.
        """,
        metadata={
            "title": "Introduction to Python",
            "category": "Programming",
            "language": "Python",
            "level": "Beginner",
            "author": "John"
        }
    ),

    Document(
        page_content="""
        Java is an object-oriented programming language.
        It is widely used for enterprise applications, backend
        development, Android applications, and large-scale systems.
        Java supports multithreading and platform independence.
        """,
        metadata={
            "title": "Java Programming",
            "category": "Programming",
            "language": "Java",
            "level": "Intermediate",
            "author": "David"
        }
    ),

    Document(
        page_content="""
        Machine learning is a branch of artificial intelligence
        that enables computers to learn patterns from data.
        Common machine learning algorithms include decision trees,
        linear regression, and random forests.
        """,
        metadata={
            "title": "Machine Learning Basics",
            "category": "Artificial Intelligence",
            "language": "English",
            "level": "Intermediate",
            "author": "Sarah"
        }
    ),

    Document(
        page_content="""
        MongoDB is a NoSQL database that stores information
        in flexible, JSON-like documents. It is commonly used
        in modern web applications and Node.js backend systems.
        MongoDB supports indexing, aggregation, and replication.
        """,
        metadata={
            "title": "MongoDB Database",
            "category": "Database",
            "language": "English",
            "level": "Beginner",
            "author": "Alex"
        }
    )
]

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

#docs = [doc.page_content for doc in documents]
#print("Total documents:", len(docs))
#print("1st document content:", docs[0])

#store vectors in Chroma vector store
vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    collection_name="my_vector_store",
    persist_directory="vector_store_data"
)

#print("Vector store created and persisted successfully.")

data = vector_store.get(
    include=["documents", "metadatas", "embeddings"]
)

print("Data:", data)

#print("embeddings :" , data["embeddings"])
#print("documents :", data["documents"])
#print("metadatas :", data["metadatas"])
#print("ids :", data["ids"])
# for i in range(len(data["ids"])):

#     print("\n------------------------------")
#     print("Document ID:", data["ids"][i])

#     print("\nDocument:")
#     print(data["documents"][i])

#     print("\nMetadata:")
#     print(data["metadatas"][i])

#     print("\nEmbedding:")
#     print(data["embeddings"][i])

#     print("\nVector Dimensions:")
#     print(len(data["embeddings"][i]))

# result = vector_store.similarity_search(
#     query = "best language for GEN Ai",
#     k=2
# )
# print(result)

# result = vector_store.similarity_search_with_score(
#     query="best language for GEN Ai",
#     k=2
# )

# for doc, score in result:

#     print("\nTitle:", doc.metadata["title"])
#     print("Content:", doc.page_content)
#     print("Distance:", score)
queries = [
    "Which technology helps build AI applications?",
    "What is used to create enterprise backend systems?",
    "Explain databases that store flexible JSON-like records."
]

for query in queries:

    print("\nQUERY:", query)

    results = vector_store.similarity_search(query, k=2)

    for doc in results:
        print("Title:", doc.metadata["title"])