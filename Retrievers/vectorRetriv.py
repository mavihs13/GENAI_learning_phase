from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents = [
    Document(page_content="Dogs are great pets for families.", metadata={"source": "mammal-pets-day"}),
    Document(page_content="Cats are independent pets but good for apartments.", metadata={"source": "mammal-pets-day"}),
    Document(page_content="Birds can be colorful and fun, and some can even talk!", metadata={"source": "bird-day"}),
    Document(page_content="Fish come in a variety of shapes and sizes. You can keep them as pets too!", metadata={"source": "fish-day"})
]

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=model,
    collection_name="retriever_test",
    persist_directory="vector_store_data"
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 1}

)

query = input("Enter a query to search the vector store: ")

results = retriever.invoke(query)

for i, doc in enumerate(results):
    print(f"\nDocument {i+1}:")
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)