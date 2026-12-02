from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path='REPOMIND_AI',
    glob="**/*.pdf",
    loader_cls=PyPDFLoader
)

#docs  = loader.load() #for small files, use load to load all documents into memory at once
lazy_docs = loader.lazy_load() # for large files, use lazy_load to avoid loading all documents into memory at once 
# This approach is memory-efficient and generate a generator object that yields documents one at a time

# print(len(docs))
# content = docs[0].page_content
# print(content)
# metadata = docs[0].metadata
# print(metadata)

for doc in lazy_docs:
    print(doc.page_content)
    print("-----------")
    print(doc.metadata)

