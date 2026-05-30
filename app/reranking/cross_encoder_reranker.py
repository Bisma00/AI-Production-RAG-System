from sentence_transformers import CrossEncoder

from app.config.settings import settings


class CrossEncoderReranker:

    def __init__(self):

        self.model = CrossEncoder(
            settings.CROSS_ENCODER_MODEL
        )

    def rerank(self, query, documents, top_k=3):

        pairs = [
            [query, doc]
            for doc in documents
        ]

        scores = self.model.predict(
            pairs
        )

        scored_docs = list(
            zip(documents, scores)
        )

        ranked_docs = sorted(
            scored_docs,
            key=lambda x: x[1],
            reverse=True
        )

        return [
            doc[0]
            for doc in ranked_docs[:top_k]
        ]