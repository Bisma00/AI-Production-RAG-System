from fastapi import APIRouter

from app.api.schemas import (

    QueryRequest,

    QueryResponse
)

from app.generation.rag_pipeline import RAGPipeline


router = APIRouter()

pipeline = RAGPipeline()


@router.post(

    "/query",

    response_model=QueryResponse
)

def query_rag(request: QueryRequest):

    result = pipeline.run(
        request.query
    )

    return QueryResponse(

        query=result["query"],

        answer=result["answer"],

        model=result["model"],

        latency=result["latency"],

        sources=[
            source["source"]
            for source in result["sources"]
        ]
    )