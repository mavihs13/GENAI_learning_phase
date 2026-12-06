
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

# Step 1: Read Python file
with open("embeddingWithChunks.py", "r", encoding="utf-8") as file:
    data = file.read()

# Step 2: Create Python-specific splitter
docs_splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=50,
    chunk_overlap=15
)

# Step 3: Split code
chunks = docs_splitter.split_text(data)

# Step 4: Display results
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:")
    print(chunk)
