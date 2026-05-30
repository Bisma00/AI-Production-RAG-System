from app.generation.rag_pipeline import RAGPipeline


pipeline = RAGPipeline()


query = "What are office timings?"


response = pipeline.run(
    query
)


print("\nANSWER:\n")

print(response["answer"])


print("\nMODEL USED:\n")

print(response["model"])


print("\nLATENCY:\n")

print(response["latency"])


print("\nSOURCES:\n")

for source in response["sources"]:

    print(source["source"])