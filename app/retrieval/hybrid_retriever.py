from app.core.vector_store import VectorStore

from app.retrieval.dense_retriever import DenseRetriever

from app.retrieval.bm25_retriever import BM25Retriever

from app.retrieval.rrf_fusion import RRFFusion


class HybridRetriever:

    def __init__(self):

        self.vector_store = VectorStore()

        self.vector_store.load()

        self.documents = self.vector_store.documents

        self.dense_retriever = DenseRetriever()

        self.sparse_retriever = BM25Retriever(
            self.documents
        )

        self.rrf = RRFFusion()

    def retrieve(self, query, top_k=5):

        dense_results = self.dense_retriever.retrieve(
            query,
            top_k
        )

        sparse_results = self.sparse_retriever.retrieve(
            query,
            top_k
        )

        fused_results = self.rrf.fuse(
            dense_results,
            sparse_results
        )

        return fused_results[:top_k]