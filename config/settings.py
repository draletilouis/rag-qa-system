from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
     
     # API Configuration

    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8000
    API_TITLE: str = "RAG Q&A System"
    API_VERSION: str = "0.1.0"
    
    # LLM Configuration
    
    OPENAI_API_KEY: str
    MODEL_NAME: str = "gpt-4"
    TEMPERATURE: float = 0.7
    MAX_TOKENS: int = 500
    
    # Vector Database Configuration
 
    PINECONE_API_KEY: str
    PINECONE_ENVIRONMENT: str
    INDEX_NAME: str = "rag-qa-index"
    
    # Embedding Configuration
     
    EMBEDDING_MODEL: str = "text-embedding-ada-002"
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    
    # Retrieval Configuration

    TOP_K: int = 5  # Number of chunks to retrieve
    SIMILARITY_THRESHOLD: float = 0.7
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False  # Allow lowercase env vars


# Create a singleton instance
settings = Settings()

# For debugging - prints all settings (without secrets)
if __name__ == "__main__":
    print("Current Settings:")
    print(f"API Host: {settings.API_HOST}:{settings.API_PORT}")
    print(f"Model: {settings.MODEL_NAME}")
    print(f"Embedding Model: {settings.EMBEDDING_MODEL}")
    print(f"Chunk Size: {settings.CHUNK_SIZE}")
    print(f"Top K: {settings.TOP_K}")