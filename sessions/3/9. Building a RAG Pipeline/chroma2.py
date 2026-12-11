
import chromadb
from chromadb.utils import embedding_functions

embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

chroma_client = chromadb.Client()  # in-memory client for this session

collection = chroma_client.create_collection(
    name="cloudnest_support",
    embedding_function=embedding_fn,
)

documents = [
    "Python is an easy programming language for beginners.",
    "Python has a simple syntax and is easy to learn.",
    "Python is widely used in machine learning.",
    "Python is commonly used for data science and analytics.",
    "Python provides many powerful libraries like NumPy and Pandas.",
    "Java is a popular object-oriented programming language.",
    "Java is widely used for enterprise application development.",
    "Machine learning uses algorithms to learn from data.",
    "Deep learning is a subset of machine learning.",
    "Python is popular for artificial intelligence development."
]

collection.add(
    ids=[str(i) for i in range(len(documents))],
    documents=documents
)

results = collection.query(
    query_texts=["What is CloudNest's per-file upload size limit on the Pro plan?"],
    n_results=2,
)

def retrieve_context(query, n_results=2):
    results = collection.query(query_texts=[query], n_results=n_results)
    return results["documents"][0]


chunks = retrieve_context("How do I turn on two-factor authentication?")
for i, chunk in enumerate(chunks, start=1):
    print(f"[{i}] {chunk}")