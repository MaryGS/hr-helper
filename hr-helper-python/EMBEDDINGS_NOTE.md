# Embeddings with OpenAI and Anthropic

## Important Note About Anthropic Embeddings

**Anthropic does not currently offer a dedicated embeddings API** like OpenAI does. OpenAI has a specific `embeddings` endpoint that generates vector embeddings optimized for semantic search.

## Recommended Approach

### Option 1: Use OpenAI for Embeddings (Recommended)
- Use **OpenAI** for generating embeddings (semantic search)
- Use **Anthropic** (Claude) for chat/completions if desired
- This is the most efficient approach

### Option 2: Use OpenAI for Both
- Use OpenAI for both embeddings and chat
- Simpler setup, proven embeddings API

### Option 3: Alternative Embedding Solutions
If you want to use Anthropic for chat but need embeddings:
1. **Use sentence-transformers locally** (free, runs on your server)
2. **Use a third-party embedding service** (Cohere, Hugging Face, etc.)
3. **Use OpenAI embeddings** even when using Anthropic for chat (hybrid approach)

## Current Implementation

The `EmbeddingService` class supports:
- ✅ **OpenAI embeddings**: Full support via OpenAI embeddings API
- ⚠️ **Anthropic embeddings**: Placeholder (Anthropic doesn't have embeddings API)

## Configuration

In your `.env` file:
```env
# For embeddings (semantic search)
EMBEDDING_PROVIDER=openai
OPENAI_API_KEY=your_key_here

# For chat/completions (optional, can use Anthropic)
LLM_PROVIDER=openai  # or "anthropic"
ANTHROPIC_API_KEY=your_key_here  # if using Anthropic for chat
```

## Best Practice

**Use OpenAI for embeddings** - it's specifically designed for this purpose and provides high-quality vector embeddings for semantic search.


