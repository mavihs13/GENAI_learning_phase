from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import  PyPDFLoader

load = PyPDFLoader("Shivam_camp.pdf")
docs = load.load()

docs_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=0,
    add_start_index=True,
    separators=" "
)

docs_chunks = docs_splitter.split_documents(docs)

print("Total document chunks:", len(docs_chunks))
print(docs_chunks[0].page_content)
print(docs_chunks)