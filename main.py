from fastapi import FastAPI

from app.api.routes import router


app = FastAPI(
    title="AI Production RAG System",
    version="1.0.0"
)


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


app.include_router(router)