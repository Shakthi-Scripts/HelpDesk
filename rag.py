import pickle
import faiss
from sentence_transformers import SentenceTransformer


print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")


print("Loading vector database...")
index = faiss.read_index("vector_store/helpdesk.index")


with open("vector_store/tickets.pkl", "rb") as f:
    df = pickle.load(f)

print(f"Loaded {len(df)} tickets")


def retrieve(query, top_k=3):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):
        row = df.iloc[idx]

        results.append({
            "question": row["question"],
            "answer": row["answer"],
            "category": row["category"],
            "similarity": float(score)
        })

    return results