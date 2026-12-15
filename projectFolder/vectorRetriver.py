
import streamlit as st

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Document Retriever",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Semantic Document Search")
st.write("Upload your documents and search using natural language.")

# -------------------------------
# Load Embedding Model
# -------------------------------

@st.cache_resource
def load_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

model = load_embedding_model()

# -------------------------------
# Session State
# -------------------------------

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

# -------------------------------
# Sidebar: Add Documents
# -------------------------------

st.sidebar.header("📄 Add Documents")

num_docs = st.sidebar.number_input(
    "Number of documents",
    min_value=1,
    max_value=10,
    value=2
)

documents = []

for i in range(num_docs):

    st.sidebar.subheader(f"Document {i+1}")

    content = st.sidebar.text_area(
        f"Enter document {i+1} content",
        key=f"content_{i}"
    )

    source = st.sidebar.text_input(
        f"Enter document {i+1} source",
        value=f"document-{i+1}",
        key=f"source_{i}"
    )

    if content.strip():
        documents.append(
            Document(
                page_content=content,
                metadata={"source": source}
            )
        )

# -------------------------------
# Create Vector Store
# -------------------------------

if st.sidebar.button("Create Vector Store"):

    if not documents:
        st.sidebar.error("Please enter at least one document.")

    else:

        with st.spinner("Creating embeddings and storing documents..."):

            st.session_state.vector_store = Chroma.from_documents(
                documents=documents,
                embedding=model,
                collection_name="streamlit_retriever",
                persist_directory="vector_store_data"
            )

        st.sidebar.success(
            f"{len(documents)} documents stored successfully!"
        )

# -------------------------------
# Search Section
# -------------------------------

st.header("Ask Your Question")

query = st.text_input(
    "Enter your query",
    placeholder="Example: Which animals are good pets?"
)

k = st.slider(
    "Number of relevant documents to retrieve",
    min_value=1,
    max_value=5,
    value=2
)

if st.button("Search"):

    if st.session_state.vector_store is None:
        st.error("Please create the vector store first.")

    elif not query.strip():
        st.warning("Please enter a query.")

    else:

        retriever = st.session_state.vector_store.as_retriever(
            search_kwargs={"k": k}
        )

        with st.spinner("Searching relevant documents..."):

            results = retriever.invoke(query)

        st.subheader("Search Results")

        if not results:
            st.info("No documents found.")

        for i, doc in enumerate(results):

            with st.expander(f"Document {i+1}", expanded=True):

                st.write("**Content:**")
                st.write(doc.page_content)

                st.write("**Metadata:**")
                st.json(doc.metadata)

