from app.retrieval.hybrid_retriever import HybridRetriever

from app.reranking.cross_encoder_reranker import CrossEncoderReranker


query = "What are office timings?"


retriever = HybridRetriever()

results = retriever.retrieve(
    query
)


reranker = CrossEncoderReranker()

reranked_results = reranker.rerank(
    query,
    results
)


print("\nReranked Results:\n")

for i, result in enumerate(reranked_results):

    print(f"\nResult {i+1}:\n")

    print(result)