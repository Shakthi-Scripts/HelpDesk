from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data paths
DATASET_PATH = BASE_DIR / "data" / "tickets.csv"

VECTOR_STORE = BASE_DIR / "vector_store"

INDEX_FILE = VECTOR_STORE / "helpdesk.index"

METADATA_FILE = VECTOR_STORE / "tickets.pkl"

# Models
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

GENERATOR_MODEL = "google/flan-t5-small"

# Retrieval settings
TOP_K = 3

SIMILARITY_THRESHOLD = 0.65