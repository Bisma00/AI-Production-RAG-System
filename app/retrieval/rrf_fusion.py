class RRFFusion:

    def __init__(self, k=60):

        self.k = k

    def fuse(self, dense_results, sparse_results):

        scores = {}

        documents = {}

        for rank, doc in enumerate(dense_results):

            key = doc["content"]

            documents[key] = doc

            scores[key] = scores.get(key, 0) + (
                1 / (self.k + rank + 1)
            )

        for rank, doc in enumerate(sparse_results):

            key = doc["content"]

            documents[key] = doc

            scores[key] = scores.get(key, 0) + (
                1 / (self.k + rank + 1)
            )

        ranked = sorted(
            scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

        combined = [
            documents[key]
            for key, _ in ranked
        ]

        return combined