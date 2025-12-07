"""
Application configuration management
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # API Configuration
    API_V1_PREFIX: str = "/api/v1"
    DEBUG: bool = False
    
    # CORS Configuration
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5000"]
    
    # AWS S3 Configuration
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_REGION: str = "us-east-1"
    S3_BUCKET_NAME: str = ""
    S3_BUCKET_PREFIX: str = "cv-storage"  # Prefix for CV files in S3
    
    # LLM Configuration
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # Alternative LLM Providers (optional)
    ANTHROPIC_API_KEY: str = ""
    ANTHROPIC_MODEL: str = "claude-3-opus-20240229"
    LLM_PROVIDER: str = "openai"  # "openai" or "anthropic"
    
    # Embedding Provider Configuration
    EMBEDDING_PROVIDER: str = "openai"  # "openai" or "anthropic"
    # Note: Anthropic doesn't have a dedicated embeddings API, 
    # but we can use their models for embeddings via their API
    
    # Vector Database Configuration
    VECTOR_DB_TYPE: str = "chromadb"  # "chromadb", "pinecone", or "postgres"
    CHROMADB_PATH: str = "./chroma_db"
    PINECONE_API_KEY: str = ""
    PINECONE_ENVIRONMENT: str = ""
    PINECONE_INDEX_NAME: str = ""
    
    # Database Configuration (for metadata storage)
    DATABASE_URL: str = "sqlite:///./hr_helper.db"  # Default to SQLite
    DATABASE_TYPE: str = "sqlite"  # "sqlite", "postgresql", or "mongodb"
    
    # Authentication Configuration
    JWT_SECRET_KEY: str = ""
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # File Upload Configuration
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: List[str] = [".pdf", ".docx", ".doc", ".txt"]
    
    # Application Settings
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Create settings instance
settings = Settings()
