
import os
import streamlit as st
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    Language
)

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Code Chunk Explorer",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Code Chunk Explorer")
st.caption("Scan your project, split source files, and inspect LangChain Documents.")

# -------------------------------
# Language Mapping
# -------------------------------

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

ignored_dirs = {
    "node_modules",
    ".git",
    "venv",
    ".venv",
    "__pycache__",
    "dist",
    "build"
}


# -------------------------------
# Project Scanner Function
# -------------------------------

def scan_project(project_path, chunk_size, chunk_overlap):

    all_chunks = []
    file_details = []
    skipped_files = []

    for root, dirs, files in os.walk(project_path):

        dirs[:] = [
            directory for directory in dirs
            if directory not in ignored_dirs
        ]

        for filename in files:

            file_path = Path(root) / filename
            extension = file_path.suffix.lower()

            if extension not in language_mapping:
                continue

            try:
                code = file_path.read_text(encoding="utf-8")

                if not code.strip():
                    continue

                language = language_mapping[extension]

                splitter = RecursiveCharacterTextSplitter.from_language(
                    language=language,
                    chunk_size=chunk_size,
                    chunk_overlap=chunk_overlap
                )

                document = Document(
                    page_content=code,
                    metadata={
                        "source": str(file_path),
                        "language": language.value,
                        "filename": filename
                    }
                )

                chunks = splitter.split_documents([document])

                for index, chunk in enumerate(chunks):
                    chunk.metadata["chunk_index"] = index
                    all_chunks.append(chunk)

                file_details.append({
                    "filename": filename,
                    "path": str(file_path),
                    "language": language.value,
                    "chunks": len(chunks)
                })

            except (UnicodeDecodeError, OSError) as error:
                skipped_files.append({
                    "filename": filename,
                    "error": str(error)
                })

    return all_chunks, file_details, skipped_files


# -------------------------------
# Sidebar Settings
# -------------------------------

st.sidebar.header("⚙️ Configuration")

project_path = st.sidebar.text_input(
    "Project Directory",
    value=r"C:\Users\shiva\OneDrive\Desktop\langchainmodel\documentLoader"
)

chunk_size = st.sidebar.slider(
    "Chunk Size",
    min_value=100,
    max_value=3000,
    value=1000,
    step=100
)

chunk_overlap = st.sidebar.slider(
    "Chunk Overlap",
    min_value=0,
    max_value=500,
    value=100,
    step=10
)

st.sidebar.caption(
    "Chunk size and overlap are measured in characters by default."
)

scan_button = st.sidebar.button(
    "🚀 Scan & Split Project",
    use_container_width=True
)


# -------------------------------
# Scan Project
# -------------------------------

if scan_button:

    if not os.path.isdir(project_path):
        st.error("Invalid project directory. Please enter a valid folder path.")

    elif chunk_overlap >= chunk_size:
        st.error("Chunk overlap must be smaller than chunk size.")

    else:
        with st.spinner("Scanning files and creating chunks..."):

            all_chunks, file_details, skipped_files = scan_project(
                project_path,
                chunk_size,
                chunk_overlap
            )

        st.session_state["all_chunks"] = all_chunks
        st.session_state["file_details"] = file_details
        st.session_state["skipped_files"] = skipped_files

        st.success("Project scanning completed!")


# -------------------------------
# Display Results
# -------------------------------

if "all_chunks" in st.session_state:

    all_chunks = st.session_state["all_chunks"]
    file_details = st.session_state["file_details"]
    skipped_files = st.session_state["skipped_files"]

    total_files = len(file_details)
    total_chunks = len(all_chunks)

    # Metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Files Processed", total_files)
    col2.metric("Total Chunks", total_chunks)
    col3.metric("Skipped Files", len(skipped_files))

    st.divider()

    # Tabs
    tab1, tab2, tab3 = st.tabs([
        "📁 Files",
        "🧩 Chunks Explorer",
        "📊 Summary"
    ])

    # ---------------------------
    # Tab 1: Files
    # ---------------------------

    with tab1:

        st.subheader("Processed Files")

        if file_details:
            st.dataframe(
                file_details,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No supported source files found.")

    # ---------------------------
    # Tab 2: Chunks Explorer
    # ---------------------------

    with tab2:

        st.subheader("Explore Generated Chunks")

        if all_chunks:

            selected_file = st.selectbox(
                "Select a file",
                options=sorted(set(
                    chunk.metadata["source"]
                    for chunk in all_chunks
                ))
            )

            file_chunks = [
                chunk for chunk in all_chunks
                if chunk.metadata["source"] == selected_file
            ]

            selected_index = st.selectbox(
                "Select a chunk",
                options=range(len(file_chunks)),
                format_func=lambda x: f"Chunk {x + 1}"
            )

            selected_chunk = file_chunks[selected_index]

            st.markdown("#### Code Content")

            st.code(
                selected_chunk.page_content,
                language=selected_chunk.metadata["language"]
            )

            st.markdown("#### Document Metadata")

            st.json(selected_chunk.metadata)

            st.caption(
                f"Characters in this chunk: "
                f"{len(selected_chunk.page_content)}"
            )

        else:
            st.info("No chunks available.")

    # ---------------------------
    # Tab 3: Summary
    # ---------------------------

    with tab3:

        st.subheader("Project Summary")

        if file_details:

            language_counts = {}

            for file in file_details:
                language = file["language"]

                language_counts[language] = (
                    language_counts.get(language, 0) + 1
                )

            st.markdown("**Files by programming language**")

            st.bar_chart(language_counts)

            st.markdown("**Chunk distribution**")

            st.bar_chart({
                file["filename"]: file["chunks"]
                for file in file_details
            })

        if skipped_files:

            st.markdown("#### Files that could not be read")

            st.dataframe(
                skipped_files,
                use_container_width=True,
                hide_index=True
            )

    # ---------------------------
    # Download Chunks
    # ---------------------------

    if all_chunks:

        export_data = "\n\n".join(
            f"FILE: {chunk.metadata['source']}\n"
            f"CHUNK: {chunk.metadata['chunk_index']}\n"
            f"LANGUAGE: {chunk.metadata['language']}\n\n"
            f"{chunk.page_content}"
            for chunk in all_chunks
        )

        st.download_button(
            "⬇️ Download All Chunks",
            data=export_data,
            file_name="project_chunks.txt",
            mime="text/plain"
        )
