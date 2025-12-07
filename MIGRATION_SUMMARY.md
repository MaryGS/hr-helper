# Migration Summary: Quick Reference

## Architecture Changes

### Before (Azure-based)
```
React Frontend
    ↓
C# .NET Backend
    ↓
├── Azure Document Intelligence → Extract CV data
├── Azure Cognitive Search → Index & search CVs
├── Azure Blob Storage → Store documents
├── Azure Text Analytics → Detect language
├── Azure Translator → Translate content
└── OpenAI API → Chat & translations
```

### After (Python + S3 + LLMs)
```
React Frontend (unchanged)
    ↓
Python Backend (FastAPI/Flask)
    ↓
├── LLM (OpenAI/Claude) → Extract CV data from S3 files
├── Vector DB (ChromaDB/Pinecone) → Semantic search
├── AWS S3 → Store documents
├── LLM → Detect language
├── LLM → Translate content
└── LLM → Chat & answer generation
```

## Key Replacements

| Azure Service | Replacement |
|--------------|-------------|
| Azure Document Intelligence | LLM reads files from S3 and extracts structured data |
| Azure Cognitive Search | Vector database (embeddings) + LLM-based search |
| Azure Blob Storage | AWS S3 |
| Azure Text Analytics | LLM or `langdetect` library |
| Azure Translator | LLM-based translation |
| Azure AD Authentication | OAuth2/JWT |

## Core Services to Build

1. **S3 Service** - File upload/download
2. **Document Reader** - Extract text from PDFs/DOCX
3. **LLM Extractor** - Extract structured CV data using LLM
4. **Embedding Service** - Generate vector embeddings
5. **Search Service** - Semantic search using vectors
6. **Language Services** - Detection and translation via LLM
7. **Question Processor** - Understand user queries
8. **Answer Generator** - Format responses
9. **Auth Service** - JWT/OAuth2

## API Endpoints

- `POST /api/document/upload` - Upload CV, extract data, store in S3
- `POST /api/chat/answer` - Process chat queries, return candidates
- `GET /health` - Health check

## Technology Stack

- **Backend**: Python 3.10+, FastAPI
- **Storage**: AWS S3
- **LLM**: OpenAI GPT-4/Claude
- **Vector DB**: ChromaDB (or Pinecone)
- **Database**: PostgreSQL/MongoDB (for metadata)
- **Auth**: JWT tokens

## Migration Phases

1. **Setup** - Python project, S3 configuration
2. **Storage** - Replace Azure Blob with S3
3. **Extraction** - Replace Document Intelligence with LLM
4. **Search** - Replace Cognitive Search with vector search
5. **Language** - Replace Azure services with LLM
6. **Chat** - Update question-answer service
7. **Auth** - Replace Azure AD
8. **API** - Create all endpoints
9. **Testing** - Comprehensive testing
10. **Deployment** - Deploy to production

## Estimated Timeline

**24-35 days** (depending on complexity)

## Cost Impact

- **Savings**: No Azure service subscriptions
- **New Costs**: 
  - S3 storage (~$0.023/GB)
  - LLM API calls (varies by usage)
  - Vector database (free tier available)

## Decision Points

1. **LLM Provider**: OpenAI vs Anthropic vs Open Source
2. **Vector DB**: ChromaDB vs Pinecone vs PostgreSQL+pgvector
3. **Web Framework**: FastAPI vs Flask
4. **Database**: PostgreSQL vs MongoDB vs SQLite
5. **Auth**: OAuth2 vs JWT vs API Keys

See `MIGRATION_PLAN.md` for detailed step-by-step instructions.



