from pydantic import BaseModel


class QueryRequest(BaseModel):

    query: str


class QueryResponse(BaseModel):

    query: str

    answer: str

    model: str | None

    latency: float

    sources: list