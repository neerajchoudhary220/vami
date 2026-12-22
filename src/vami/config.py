from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
CHROMA_DB_PATH = DATA_DIR / "chromadb"

OLLAMA_HOST = "http://160.250.204.157:6080"

LLM_MODEL = "llama3.2:3b"

EMBEDDING_MODEL = "nomic-embed-text"

MEMORY_COLLECTION = "vami_semantic_memory"

MEMORY_SEARCH_LIMIT = 5

TUNNEL_TOKEN="ollama-tunner-1234"