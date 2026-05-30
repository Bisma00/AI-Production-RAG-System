from app.core.vector_store import VectorStore


class DenseRetriever:

    def __init__(self):

        self.vector_store = VectorStore()

        self.vector_store.load()

    def retrieve(self, query, top_k=5):

        return self.vector_store.search(
            query,
            top_k
        )