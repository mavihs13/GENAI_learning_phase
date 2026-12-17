
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# 1. Embedding Model
# ==========================================

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# ==========================================
# 2. LLM Model
# ==========================================

llm_model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5
)

# ==========================================
# 3. Output Parser
# ==========================================

parser = StrOutputParser()

# ==========================================
# 4. Prompt Template
# ==========================================

template = PromptTemplate(
    template="""
    You are a helpful AI assistant.

    Answer the following question using the provided context.

    Question:
    {query}

    Context:
    {retrieval}

    Instructions:
    1. Give a clear and accurate answer.
    2. Use only the provided context.
    3. Explain the answer in simple language.
    4. If the answer is not available in the context,
       clearly mention that.
    """,
    input_variables=["query", "retrieval"]
)

# ==========================================
# 5. Documents
# ==========================================

documents = [

    Document(
        page_content="""
        Artificial Intelligence (AI) is a broad field of computer science
        that focuses on developing machines capable of performing tasks
        that typically require human intelligence. These tasks include
        problem-solving, decision-making, language understanding, pattern
        recognition, and visual perception. AI systems use algorithms,
        statistical models, and large datasets to simulate intelligent
        behavior. Modern AI applications include virtual assistants,
        autonomous vehicles, recommendation systems, and intelligent
        healthcare solutions.
        """,
        metadata={
            "source": "artificial-intelligence",
            "category": "technology",
            "difficulty": "intermediate"
        }
    ),

    Document(
        page_content="""
        Machine Learning is a subset of Artificial Intelligence that
        enables computers to learn patterns from historical data without
        being explicitly programmed for every task. It is generally divided
        into supervised learning, unsupervised learning, and reinforcement
        learning. Supervised learning uses labeled datasets for prediction
        and classification, whereas unsupervised learning identifies hidden
        patterns in unlabeled data. Reinforcement learning trains agents
        through rewards and penalties based on their actions.
        """,
        metadata={
            "source": "machine-learning",
            "category": "technology",
            "difficulty": "advanced"
        }
    ),

    Document(
        page_content="""
        Deep Learning is a specialized area of machine learning that uses
        artificial neural networks containing multiple layers to process
        complex information. These networks learn hierarchical
        representations from large amounts of data. Convolutional Neural
        Networks (CNNs) are commonly used in image classification and
        object detection, while Recurrent Neural Networks (RNNs) and
        Transformers are used for sequential data and natural language
        processing. Deep learning requires substantial computational
        resources and is widely used in speech recognition and computer vision.
        """,
        metadata={
            "source": "deep-learning",
            "category": "technology",
            "difficulty": "advanced"
        }
    ),

    Document(
        page_content="""
        Generative Artificial Intelligence refers to models capable of
        creating new content such as text, images, audio, videos, and
        programming code. Large Language Models (LLMs) are trained on
        massive text datasets to understand language patterns and generate
        human-like responses. Transformer architecture, attention
        mechanisms, and tokenization are important components of modern
        language models. Applications include conversational assistants,
        automated content generation, code completion, and document analysis.
        """,
        metadata={
            "source": "generative-ai",
            "category": "technology",
            "difficulty": "advanced"
        }
    ),

    Document(
        page_content="""
        Retrieval-Augmented Generation (RAG) is an architecture that
        combines information retrieval with generative language models.
        Instead of relying entirely on knowledge learned during training,
        a RAG system retrieves relevant information from an external
        knowledge source before generating a response. Documents are
        divided into smaller chunks, converted into numerical embeddings,
        and stored in a vector database. When a user submits a query,
        semantic search retrieves relevant chunks that are provided to
        the language model as additional context. RAG helps improve
        factual grounding and allows applications to use updated private data.
        """,
        metadata={
            "source": "rag-architecture",
            "category": "generative-ai",
            "difficulty": "advanced"
        }
    ),

    Document(
        page_content="""
        Vector databases are specialized databases designed to store,
        index, and retrieve high-dimensional numerical vectors called
        embeddings. These embeddings represent the semantic meaning of
        text, images, and other data. Unlike traditional keyword-based
        databases, vector databases support similarity search using
        mathematical distance measures such as cosine similarity,
        Euclidean distance, and dot product. Popular vector databases
        include Chroma, Pinecone, Weaviate, and Milvus. They are widely
        used in recommendation engines, semantic search, and RAG systems.
        """,
        metadata={
            "source": "vector-databases",
            "category": "database",
            "difficulty": "advanced"
        }
    ),

    Document(
        page_content="""
        Cybersecurity focuses on protecting computer systems, networks,
        applications, and sensitive information from unauthorized access,
        attacks, and data breaches. Common threats include phishing,
        ransomware, malware, SQL injection, and denial-of-service attacks.
        Organizations use encryption, firewalls, intrusion detection
        systems, multi-factor authentication, and regular security audits
        to protect their infrastructure. Artificial Intelligence is also
        being used to detect unusual network behavior and identify
        potential security threats through anomaly detection.
        """,
        metadata={
            "source": "cybersecurity",
            "category": "security",
            "difficulty": "intermediate"
        }
    ),

    Document(
        page_content="""
        Cloud computing provides on-demand access to computing resources
        such as servers, databases, storage, networking, and software
        through the internet. Its primary service models are Infrastructure
        as a Service (IaaS), Platform as a Service (PaaS), and Software
        as a Service (SaaS). Cloud platforms such as Amazon Web Services,
        Microsoft Azure, and Google Cloud offer scalable infrastructure.
        Cloud computing reduces hardware maintenance costs, supports
        flexible resource allocation, and enables applications to handle
        changing workloads efficiently.
        """,
        metadata={
            "source": "cloud-computing",
            "category": "cloud",
            "difficulty": "intermediate"
        }
    )

]

# ==========================================
# 6. Create Vector Store
# ==========================================

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    collection_name="my_vector_store",
    persist_directory="vector_store_data"
)

print("Vector Store Created Successfully!")

# ==========================================
# 7. Create Retriever
# ==========================================

retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 2,
        "fetch_k": 10,
        "lambda_mult": 0.5
    }
)

# ==========================================
# 8. User Query
# ==========================================

query = input("\nEnter your query: ")

# ==========================================
# 9. Retrieve Relevant Documents
# ==========================================

results = retriever.invoke(query)

# Convert Document objects into plain text
retrieved_text = "\n\n".join(
    doc.page_content for doc in results
)

# ==========================================
# 10. Generate Final Response
# ==========================================

chain = template | llm_model | parser

finalOutput = chain.invoke({
    "query": query,
    "retrieval": retrieved_text
})

# ==========================================
# 11. Store Complete Execution History
# ==========================================

docs = []

# Store user query
docs.append(
    Document(
        page_content=query,
        metadata={
            "type": "query"
        }
    )
)

# Store retrieved documents
for result in results:

    docs.append(
        Document(
            page_content=result.page_content,
            metadata={
                "type": "retrieved",
                "source": result.metadata.get("source"),
                "category": result.metadata.get("category"),
                "difficulty": result.metadata.get("difficulty")
            }
        )
    )

# Store final generated response
docs.append(
    Document(
        page_content=finalOutput,
        metadata={
            "type": "response"
        }
    )
)

# ==========================================
# 12. Display Complete Execution History
# ==========================================

print("\n" + "=" * 60)
print("           COMPLETE EXECUTION HISTORY")
print("=" * 60)

for i, doc in enumerate(docs, start=1):

    print(f"\nSTEP {i}: {doc.metadata['type'].upper()}")
    print("-" * 60)

    print("Content:")
    print(doc.page_content)

    if doc.metadata["type"] == "retrieved":

        print("\nSource:", doc.metadata.get("source"))
        print("Category:", doc.metadata.get("category"))
        print("Difficulty:", doc.metadata.get("difficulty"))

    print("-" * 60)

print("\nRAG Pipeline Completed Successfully!")
print(docs)