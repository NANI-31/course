
import chromadb
from sentence_transformers import SentenceTransformer
import numpy as np

# -----------------------------------
# STEP 1: Create sample documents
# -----------------------------------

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

# -----------------------------------
# STEP 2: Create embedding model
# -----------------------------------

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Generate document embeddings
document_embeddings = embedding_model.encode(
    documents,
    normalize_embeddings=True
).tolist()

# -----------------------------------
# STEP 3: Store documents in ChromaDB
# -----------------------------------

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="mmr_demo",
    metadata={"hnsw:space": "cosine"}
)

# Insert documents
collection.upsert(
    ids=[str(i) for i in range(len(documents))],
    documents=documents,
    embeddings=document_embeddings
)

print("Documents stored successfully!")

# -----------------------------------
# STEP 4: Define user query
# -----------------------------------

query = "What are the benefits and applications of Python?"

query_embedding = embedding_model.encode(
    query,
    normalize_embeddings=True
).tolist()

# -----------------------------------
# STEP 5: Normal similarity search
# -----------------------------------

print("\n===== NORMAL SIMILARITY SEARCH =====")

similarity_results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

for i, doc in enumerate(similarity_results["documents"][0], 1):
    print(f"{i}. {doc}")

# -----------------------------------
# STEP 6: MMR SEARCH
# -----------------------------------

def mmr_search(
    query_embedding,
    document_embeddings,
    documents,
    k=3,
    fetch_k=10,
    lambda_mult=0.5
):
    query_embedding = np.array(query_embedding)
    document_embeddings = np.array(document_embeddings)

    # Calculate cosine similarity
    similarity = np.dot(
        document_embeddings,
        query_embedding
    )

    # Select top fetch_k candidates
    candidate_indices = np.argsort(similarity)[::-1][:fetch_k]

    selected_indices = []

    # MMR selection
    while len(selected_indices) < k and len(candidate_indices) > 0:

        best_score = -float("inf")
        best_index = None

        for idx in candidate_indices:

            if idx in selected_indices:
                continue

            relevance = similarity[idx]

            if len(selected_indices) == 0:
                diversity = 0
            else:
                selected_embeddings = document_embeddings[selected_indices]

                diversity = np.max(
                    np.dot(selected_embeddings, document_embeddings[idx])
                )

            mmr_score = (
                lambda_mult * relevance
                - (1 - lambda_mult) * diversity
            )

            if mmr_score > best_score:
                best_score = mmr_score
                best_index = idx

        if best_index is None:
            break

        selected_indices.append(best_index)

    return [documents[i] for i in selected_indices]


print("\n===== MMR SEARCH =====")

mmr_results = mmr_search(
    query_embedding=query_embedding,
    document_embeddings=document_embeddings,
    documents=documents,
    k=3,
    fetch_k=10,
    lambda_mult=0.5
)

for i, doc in enumerate(mmr_results, 1):
    print(f"{i}. {doc}")
