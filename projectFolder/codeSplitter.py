
import os
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    Language
)

# Step 1: Define project directory
PROJECT_PATH = r"C:\Users\shiva\OneDrive\Desktop\langchainmodel\documentLoader"

# Step 2: Map extensions to languages
language_mapping = {
    ".py": Language.PYTHON,
    ".java": Language.JAVA,
    ".js": Language.JS,
    ".jsx": Language.JS,
    ".ts": Language.TS,
    ".tsx": Language.TS,
    ".cpp": Language.CPP,
    ".c": Language.C,
    ".go": Language.GO,
    ".rs": Language.RUST,
    ".php": Language.PHP,
    ".rb": Language.RUBY,
}

# Step 3: Directories we don't want to scan
ignored_dirs = {
    "node_modules",
    ".git",
    "venv",
    ".venv",
    "__pycache__",
    "dist",
    "build"
}

all_chunks = []

# Step 4: Scan every directory and file
for root, dirs, files in os.walk(PROJECT_PATH):

    # Prevent scanning ignored directories
    dirs[:] = [d for d in dirs if d not in ignored_dirs]

    for filename in files:

        file_path = Path(root) / filename

        # Detect extension
        extension = file_path.suffix.lower()

        # Skip unsupported files
        if extension not in language_mapping:
            continue

        try:
            # Read file
            code = file_path.read_text(encoding="utf-8")

            if not code.strip():
                continue

            # Detect language
            language = language_mapping[extension]

            # Create language-specific splitter
            splitter = RecursiveCharacterTextSplitter.from_language(
                language=language,
                chunk_size=1000,
                chunk_overlap=100
            )

            # Create Document
            document = Document(
                page_content=code,
                metadata={
                    "source": str(file_path),
                    "language": language.value,
                    "filename": filename
                }
            )

            # Split document
            chunks = splitter.split_documents([document])

            all_chunks.extend(chunks)

            print(f"Processed: {file_path}")
            print(f"Chunks created: {len(chunks)}")

        except (UnicodeDecodeError, OSError) as error:
            print(f"Skipped {file_path}: {error}")

# Step 5: Final result
print("\nTotal chunks:", len(all_chunks))

if all_chunks:
    print("\nFirst chunk:")
    print(all_chunks[2].page_content)
    print("\nMetadata:")
    print(all_chunks[0].metadata)
