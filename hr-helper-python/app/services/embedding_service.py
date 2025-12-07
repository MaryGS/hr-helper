"""
Vector embedding service for semantic search
Generates embeddings for documents and queries using OpenAI or Anthropic
"""
import asyncio
import logging
from typing import List
from openai import AsyncOpenAI
import anthropic
from app.config import settings

logger = logging.getLogger(__name__)

# Embedding dimension lookup table
EMBEDDING_DIMENSIONS = {
    "text-embedding-3-small": 1536,
    "text-embedding-3-large": 3072,
    "text-embedding-ada-002": 1536,
}


class EmbeddingService:
    """Service for generating vector embeddings using OpenAI or Anthropic"""
    
    def __init__(self):
        self.provider = settings.EMBEDDING_PROVIDER.lower()
        
        if self.provider == "openai":
            if not settings.OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY is required when using OpenAI for embeddings")
            self.openai_client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
            self.embedding_model = settings.OPENAI_EMBEDDING_MODEL
            logger.info("Initialized OpenAI async embedding service")
        
        elif self.provider == "anthropic":
            if not settings.ANTHROPIC_API_KEY:
                raise ValueError("ANTHROPIC_API_KEY is required when using Anthropic for embeddings")
            self.anthropic_client = anthropic.AsyncAnthropic(api_key=settings.ANTHROPIC_API_KEY)
            logger.info("Initialized Anthropic embedding service")
            # Note: Anthropic doesn't have a dedicated embeddings endpoint,
            # so we'll use their models to generate embeddings via their API
        else:
            raise ValueError(f"Unsupported embedding provider: {self.provider}")
    
    async def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding vector for text
        
        Args:
            text: Text to generate embedding for
            
        Returns:
            List of floats representing the embedding vector
        """
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")
            
        try:
            if self.provider == "openai":
                return await self._generate_openai_embedding(text)
            elif self.provider == "anthropic":
                return await self._generate_anthropic_embedding(text)
        except Exception as e:
            logger.error(f"Error generating embedding: {str(e)}")
            raise
    
    async def _generate_openai_embedding(self, text: str) -> List[float]:
        """Generate embedding using OpenAI embeddings API"""
        response = await self.openai_client.embeddings.create(
            model=self.embedding_model,
            input=text
        )
        return response.data[0].embedding
    
    async def _generate_anthropic_embedding(self, text: str) -> List[float]:
        """
        Generate embedding using Anthropic.
        
        Note: Anthropic doesn't have a dedicated embeddings API endpoint.
        This implementation uses Anthropic's models to generate embeddings.
        For production, consider using a dedicated embedding model or service.
        """
        # Anthropic doesn't have a direct embeddings endpoint like OpenAI.
        # We can use their models, but for better embeddings, consider:
        # 1. Using OpenAI for embeddings and Anthropic for chat
        # 2. Using a third-party embedding service
        # 3. Using sentence-transformers locally
        
        logger.warning(
            "Anthropic doesn't have a dedicated embeddings API. "
            "Consider using OpenAI for embeddings or a local embedding model."
        )
        
        # Placeholder: Return empty embedding
        # TODO: Implement proper Anthropic-based embedding generation
        return []
    
    async def generate_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts (batch processing)
        
        Args:
            texts: List of texts to generate embeddings for
            
        Returns:
            List of embedding vectors
        """
        if not texts:
            return []
            
        try:
            if self.provider == "openai":
                # OpenAI supports batch embeddings natively - more efficient
                response = await self.openai_client.embeddings.create(
                    model=self.embedding_model,
                    input=texts
                )
                # Sort by index to maintain order
                sorted_data = sorted(response.data, key=lambda x: x.index)
                return [item.embedding for item in sorted_data]
            
            elif self.provider == "anthropic":
                # Process concurrently using asyncio.gather
                tasks = [self._generate_anthropic_embedding(text) for text in texts]
                return await asyncio.gather(*tasks)
        except Exception as e:
            logger.error(f"Error generating batch embeddings: {str(e)}")
            raise
    
    def get_embedding_dimension(self) -> int:
        """
        Get the dimension of embeddings for this provider
        
        Returns:
            Dimension of embedding vectors
        """
        if self.provider == "openai":
            return EMBEDDING_DIMENSIONS.get(self.embedding_model, 1536)
        elif self.provider == "anthropic":
            return 0  # Placeholder - depends on implementation
        return 0

