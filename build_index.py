import os
import pickle
import faiss
import pandas as pd
from sentence_transformers import SentenceTransformer

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Loading dataset...")
df = pd.read_csv("data/tickets.csv")

# Remove rows with missing values
df = df.dropna(subset=["question", "answer", "category"])

print(f"Loaded {len(df)} tickets")

questions = df["question"].tolist()

print("Generating embeddings...")

embeddings = model.encode(
    questions,
    convert_to_numpy=True,
    normalize_embeddings=True,
    show_progress_bar=True
)

dimension = embeddings.shape[1]

# Cosine similarity using normalized vectors
index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

os.makedirs("vector_store", exist_ok=True)

faiss.write_index(index, "vector_store/helpdesk.index")

with open("vector_store/tickets.pkl", "wb") as f:
    pickle.dump(df, f)

print("===================================")
print("Vector database created successfully!")
print(f"Indexed {index.ntotal} tickets")
print("Files saved in vector_store/")
print("===================================")