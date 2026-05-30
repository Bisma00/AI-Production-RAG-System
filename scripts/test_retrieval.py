from app.retrieval.hybrid_retriever import HybridRetriever

from app.utils.logger import logger

from app.utils.latency import LatencyTracker


tracker = LatencyTracker()

tracker.start()


retriever = HybridRetriever()

query = "What are office timings?"

results = retriever.retrieve(query)


latency = tracker.stop()


logger.info(
    f"Retrieval completed in {latency} seconds"
)


print("\nHybrid Retrieval Results:\n")

for i, result in enumerate(results):

    print(f"\nResult {i+1}:\n")

    print(result)