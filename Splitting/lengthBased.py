from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import  PyPDFLoader

data = "This is a sample text that we will split into smaller chunks using the CharacterTextSplitter. The purpose of this example is to demonstrate how to use the text splitter effectively. We can specify the chunk size and overlap to control how the text is divided. This allows for better processing and analysis of large texts by breaking them down into manageable pieces."

load = PyPDFLoader("Shivam_camp.pdf")

docs = load.load()

docs_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)

textsplitter = CharacterTextSplitter(chunk_size=5, chunk_overlap=0)
chunks = textsplitter.split_text(data)
print("Total chunks:", len(chunks))
print(chunks)

docs_chunks = docs_splitter.split_documents(docs)
print("Total document chunks:", len(docs_chunks))
print(docs_chunks[0].page_content)