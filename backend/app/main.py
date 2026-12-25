
from fastapi import FastAPI
from backend.app.api import health

app = FastAPI(
    title="Enterprise Knowledge Assistant",
    description="An AI-powered enterprise RAG platform",
    version="1.0.0"
)

app.include_router(
    health.router,
    prefix="/health",
    tags=["Health"]
)


@app.get("/")
def home():
    return {
        "message": "Enterprise Knowledge Assistant API is running!"
    }
