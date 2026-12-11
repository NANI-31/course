
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

# -----------------------------------
# STEP 1: Create sample documents
# -----------------------------------

documents = [
    Document(page_content="Python is an easy programming language for beginners."),
    Document(page_content="Python has a simple syntax and is easy to learn."),
    Document(page_content="Python is widely used in machine learning."),
    Document(page_content="Python is commonly used for data science and analytics."),
    Document(page_content="Python provides many powerful libraries like NumPy and Pandas."),
    Document(page_content="Java is a popular object-oriented programming language."),
    Document(page_content="Java is widely used for enterprise application development."),
    Document(page_content="Machine learning uses algorithms to learn from data."),
    Document(page_content="Deep learning is a subset of machine learning."),
    Document(page_content="Python is popular for artificial intelligence development.")
]

# -----------------------------------
# STEP 2: Create embedding model
# -----------------------------------

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------------
# STEP 3: Store documents in ChromaDB
# -----------------------------------

db = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    collection_name="mmr_demo",
    persist_directory="./chroma_db"
)

print("Documents stored successfully!")

# -----------------------------------
# STEP 4: Define user query
# -----------------------------------

query = "What are the benefits and applications of Python?"

# -----------------------------------
# STEP 5: Normal similarity search
# -----------------------------------

print("\n===== NORMAL SIMILARITY SEARCH =====")

similarity_results = db.similarity_search(
    query=query,
    k=3
)

for i, doc in enumerate(similarity_results, 1):
    print(f"{i}. {doc.page_content}")

# -----------------------------------
# STEP 6: MMR search
# -----------------------------------

print("\n===== MMR SEARCH =====")

mmr_results = db.max_marginal_relevance_search(
    query=query,
    k=3,
    fetch_k=10,
    lambda_mult=0.5
)

for i, doc in enumerate(mmr_results, 1):
    print(f"{i}. {doc.page_content}")

# ====================
retriever = db.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 4,
        "fetch_k": 20,
        "lambda_mult": 0.5
    }
)

results = retriever.invoke(
    "What are the benefits and applications of Python?"
)

for doc in results:
    print(doc.page_content)