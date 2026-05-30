from dotenv import load_dotenv
import os

load_dotenv()


class Settings:

    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

    CROSS_ENCODER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"

    VECTOR_DB_PATH = "data/vector_store"

    TOP_K_RETRIEVAL = 5

    CHUNK_SIZE = 500

    CHUNK_OVERLAP = 50


settings = Settings()