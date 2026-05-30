import faiss
import numpy as np
import os
import pickle

from app.core.embeddings import embedding_model
from app.config.settings import settings


class VectorStore:

    def __init__(self):

        self.dimension = 384

        self.index = faiss.IndexFlatL2(
            self.dimension
        )

        self.documents = []

    def add_documents(self, chunks):

        texts = [
            chunk["content"]
            for chunk in chunks
        ]

        embeddings = embedding_model.encode(
            texts
        )

        self.index.add(
            np.array(embeddings).astype("float32")
        )

        self.documents.extend(chunks)

    def save(self):

        os.makedirs(
            settings.VECTOR_DB_PATH,
            exist_ok=True
        )

        faiss.write_index(
            self.index,
            f"{settings.VECTOR_DB_PATH}/faiss.index"
        )

        with open(
            f"{settings.VECTOR_DB_PATH}/documents.pkl",
            "wb"
        ) as f:

            pickle.dump(
                self.documents,
                f
            )

    def load(self):

        self.index = faiss.read_index(
            f"{settings.VECTOR_DB_PATH}/faiss.index"
        )

        with open(
            f"{settings.VECTOR_DB_PATH}/documents.pkl",
            "rb"
        ) as f:

            self.documents = pickle.load(f)

    def search(self, query, top_k=5):

        query_embedding = embedding_model.encode(
            [query]
        )

        distances, indices = self.index.search(
            np.array(query_embedding).astype("float32"),
            top_k
        )

        results = []

        for idx in indices[0]:

            results.append(
                {
                    "content": self.documents[idx]["content"],
                    "source": self.documents[idx]["source"],
                    "chunk_id": self.documents[idx]["chunk_id"]
                }
            )

        return results