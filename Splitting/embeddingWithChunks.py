from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import  PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings

embed_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

load = PyPDFLoader("Shivam_camp.pdf")
docs = load.load()

docs_splitter = RecursiveCharacterTextSplitter(chunk_size=1100,
                                                chunk_overlap=10)
docs_chunks = docs_splitter.split_documents(docs)

texts = [doc.page_content for doc in docs_chunks]
vectors = embed_model.embed_documents(texts)


print("Total document chunks:", len(docs_chunks))
print("Total vectors:", len(vectors))

print("1st docs chunks")
print(texts[0])

print("1st vector")
print(vectors[0])