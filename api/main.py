from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from config.settings import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    print(f"🚀 Starting {settings.API_TITLE} v{settings.API_VERSION}")
    print(f"Server running on http://{settings.API_HOST}:{settings.API_PORT}")
    print(f"Docs: http://{settings.API_HOST}:{settings.API_PORT}/docs")
    # TODO: Initialize vector database connection
    # TODO: Load embedding model
    yield
    print("👋 Shutting down gracefully...")
    # TODO: Close database connections


app = FastAPI(
    title=settings.API_TITLE,
    description="Production-grade RAG-powered question answering system with hybrid search",
    version=settings.API_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "RAG Q&A System API",
        "status": "running",
        "version": settings.API_VERSION,
        "docs": "/docs",
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "version": settings.API_VERSION,
        "model": settings.MODEL_NAME,
        "embedding_model": settings.EMBEDDING_MODEL,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True,
        log_level="info",
    )
