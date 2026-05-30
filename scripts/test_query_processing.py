from app.retrieval.query_processor import QueryProcessor


processor = QueryProcessor()


query = "What are office timings and leave policy?"


processed_queries = processor.process_query(
    query
)


print("\nProcessed Queries:\n")

for q in processed_queries:

    print(q)