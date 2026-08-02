import pickle
import faiss

from app.embedding import model
from app.config import (
    INDEX_FILE,
    METADATA_FILE,
    TOP_K,
    MIN_CONFIDENCE
)

print("Loading FAISS index...")

index = faiss.read_index(str(INDEX_FILE))

with open(METADATA_FILE, "rb") as f:
    knowledge_base = pickle.load(f)

print(f"Loaded {len(knowledge_base)} knowledge base entries.")


def retrieve(query: str, top_k: int = TOP_K):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, indices = index.search(query_embedding, top_k)

    retrieved_documents = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        confidence = float(score)

        # Ignore weak matches
        if confidence < MIN_CONFIDENCE:
            continue

        row = knowledge_base.iloc[idx]

        retrieved_documents.append({

            "question": row["question"],
            "answer": row["answer"],
            "category": row["category"],
            "confidence": round(confidence, 4)

        })

    return retrieved_documents