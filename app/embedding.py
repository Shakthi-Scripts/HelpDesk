from sentence_transformers import SentenceTransformer
from app.config import EMBEDDING_MODEL

print("Loading embedding model...")

model = SentenceTransformer(EMBEDDING_MODEL)

print("Embedding model loaded successfully.")