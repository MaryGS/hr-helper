# Migration Plan: C# Azure App → Python with S3 and LLMs

## Overview
This document outlines the complete migration plan to rewrite the HR Helper application from C# .NET (using Azure services) to Python (using S3 and LLM-based services).

## Current Architecture Analysis

### Current Stack
- **Backend**: C# .NET 8.0 with ASP.NET Core
- **Frontend**: React (can remain unchanged)
- **Azure Services Used**:
  - Azure Document Intelligence (Form Recognizer) - CV data extraction
  - Azure Cognitive Search - CV indexing and search
  - Azure Text Analytics - Language detection
  - Azure Blob Storage/Data Lake - Document storage
  - Azure AD - Authentication
  - OpenAI API - Chat completions and translations

### Target Stack
- **Backend**: Python (FastAPI or Flask)
- **Frontend**: React (unchanged)
- **Storage**: AWS S3
- **Document Processing**: LLM-based (OpenAI, Anthropic, or similar)
- **Search**: LLM-based semantic search with vector embeddings
- **Language Detection**: LLM-based
- **Translation**: LLM-based
- **Authentication**: OAuth2/JWT (alternative to Azure AD)

---

## Step-by-Step Migration Plan

### Phase 1: Project Setup and Infrastructure

#### Step 1.1: Create Python Project Structure
- [ ] Create new Python project directory
- [ ] Set up virtual environment
- [ ] Create `requirements.txt` with dependencies:
  - FastAPI (or Flask)
  - boto3 (AWS S3 SDK)
  - openai (or anthropic, etc.)
  - python-multipart (file uploads)
  - python-jose (JWT tokens)
  - passlib (password hashing)
  - pydantic (data validation)
  - uvicorn (ASGI server)
  - langchain (optional, for LLM orchestration)
  - chromadb or pinecone (vector database for semantic search)

#### Step 1.2: Set Up Configuration Management
- [ ] Create `config.py` or `.env` file for environment variables:
  - AWS credentials (access key, secret key, region)
  - S3 bucket name
  - OpenAI API key (or other LLM provider)
  - JWT secret key
  - CORS origins
  - Database connection (if needed for metadata)

#### Step 1.3: Set Up AWS S3
- [ ] Create S3 bucket for document storage
- [ ] Configure bucket policies and CORS
- [ ] Set up IAM user/role with S3 permissions
- [ ] Test S3 connection with boto3

---

### Phase 2: Replace Azure Storage with S3

#### Step 2.1: Create S3 Service Module
- [ ] Create `services/s3_service.py`:
  - Upload file to S3
  - Download file from S3
  - Generate presigned URLs for document access
  - List files in bucket
  - Delete files from bucket

#### Step 2.2: Update File Upload Endpoint
- [ ] Create `/api/document/upload` endpoint (replaces `/api/document/index-file`)
- [ ] Accept file upload via multipart form
- [ ] Upload file to S3 instead of Azure Blob Storage
- [ ] Return S3 file path/URL

---

### Phase 3: Replace Document Intelligence with LLM-Based Extraction

#### Step 3.1: Create Document Reader Service
- [ ] Create `services/document_reader.py`:
  - Download file from S3
  - Extract text from PDF (using PyPDF2, pdfplumber, or similar)
  - For images: Use OCR (Tesseract or cloud OCR) or LLM vision API
  - Handle different file formats (PDF, DOCX, images)

#### Step 3.2: Create LLM-Based Data Extraction
- [ ] Create `services/llm_extractor.py`:
  - Use LLM (OpenAI GPT-4, Claude, etc.) to extract structured data from CV text
  - Create prompt template for CV extraction
  - Parse LLM response (JSON format) to extract:
    - Name, Email, Phone
    - Professional Summary
    - Technical Skills
    - Job Role, Company, Work Period
    - Job Responsibilities
    - Education
    - Languages, Certifications
    - LinkedIn, GitHub, Address
  - Handle multiple languages (English, Spanish)
  - Return structured dictionary matching current schema

#### Step 3.3: Update Document Processing Endpoint
- [ ] Modify document upload flow:
  1. Upload file to S3
  2. Extract text from document
  3. Send text to LLM for structured extraction
  4. Store extracted data (see Phase 4)
  5. Return extraction results

---

### Phase 4: Replace Azure Cognitive Search with LLM-Based Search

#### Step 4.1: Choose Search Strategy
**Option A: Vector Database Approach (Recommended)**
- Use vector embeddings for semantic search
- Store document embeddings in vector DB (ChromaDB, Pinecone, Weaviate, or PostgreSQL with pgvector)
- Use LLM to generate embeddings for queries and documents

**Option B: LLM-Only Approach**
- Store extracted CV data in a database (PostgreSQL, MongoDB, or SQLite)
- Use LLM to understand query intent
- Use LLM to filter and rank candidates based on query

#### Step 4.2: Implement Vector Embeddings (If Option A)
- [ ] Create `services/embedding_service.py`:
  - Generate embeddings for CV documents using OpenAI embeddings API
  - Store embeddings in vector database
  - Generate query embeddings for search

#### Step 4.3: Create Search Service
- [ ] Create `services/search_service.py`:
  - Accept user query
  - Use LLM to extract keywords and understand intent (similar to current `ProcessQuestion`)
  - Perform semantic search using vector similarity (Option A) or LLM-based filtering (Option B)
  - Rank results by relevance
  - Return top candidates

#### Step 4.4: Create Data Storage Layer
- [ ] Choose storage for extracted CV data:
  - **Option 1**: PostgreSQL with JSONB columns
  - **Option 2**: MongoDB
  - **Option 3**: SQLite (for simpler deployments)
- [ ] Create database models/schemas
- [ ] Create `services/data_store.py`:
  - Store extracted CV data
  - Query CV data
  - Update CV data
  - Support language filtering

---

### Phase 5: Replace Language Detection and Translation

#### Step 5.1: LLM-Based Language Detection
- [ ] Create `services/language_detector.py`:
  - Use LLM to detect document language
  - Alternative: Use `langdetect` Python library (faster, cheaper)
  - Store language metadata with document

#### Step 5.2: LLM-Based Translation
- [ ] Create `services/translator.py`:
  - Use LLM to translate CV data to Spanish (or other languages)
  - Translate all text fields while preserving structure
  - Store translated version alongside original

---

### Phase 6: Update Chat/Question-Answer Service

#### Step 6.1: Create Question Processing Service
- [ ] Create `services/question_processor.py`:
  - Use LLM to understand query intent (replaces current `ProcessQuestion`)
  - Extract keywords
  - Determine context (role, offer, jobDescription)
  - Detect query language

#### Step 6.2: Create Answer Generation Service
- [ ] Create `services/answer_generator.py`:
  - Generate job descriptions (if query type is "jobDescription")
  - Format candidate search results
  - Use LLM to generate natural language responses
  - Support multiple languages (English, Spanish)

#### Step 6.3: Update Chat Endpoint
- [ ] Create `/api/chat/answer` endpoint (replaces `/api/openai/answer`)
- [ ] Integrate question processing
- [ ] Integrate search service
- [ ] Integrate answer generation
- [ ] Return formatted response matching current API contract

---

### Phase 7: Authentication and Authorization

#### Step 7.1: Choose Authentication Strategy
**Options:**
- OAuth2 with Google/Microsoft/GitHub
- JWT-based authentication
- API key authentication
- Custom user management

#### Step 7.2: Implement Authentication
- [ ] Create `services/auth_service.py`:
  - User registration/login
  - JWT token generation and validation
  - Role-based access control (HR.Uploader role)
- [ ] Create authentication middleware
- [ ] Protect endpoints with authentication decorators

#### Step 7.3: Update Frontend Authentication
- [ ] Remove Azure MSAL dependencies
- [ ] Implement new authentication flow
- [ ] Update API calls to use new auth tokens

---

### Phase 8: API Endpoints Migration

#### Step 8.1: Document Endpoints
- [ ] `/api/document/upload` - Upload and process CV
- [ ] `/api/document/list` - List uploaded documents (optional)
- [ ] `/api/document/{id}` - Get document details (optional)

#### Step 8.2: Chat Endpoints
- [ ] `/api/chat/answer` - Process chat queries and return answers

#### Step 8.3: Health Check
- [ ] `/health` - Health check endpoint

---

### Phase 9: Error Handling and Logging

#### Step 9.1: Error Handling
- [ ] Create custom exception classes
- [ ] Implement global error handlers
- [ ] Return consistent error responses

#### Step 9.2: Logging
- [ ] Set up logging configuration
- [ ] Log API requests/responses
- [ ] Log errors and exceptions
- [ ] Log LLM API calls (for cost tracking)

---

### Phase 10: Testing and Validation

#### Step 10.1: Unit Tests
- [ ] Test S3 service
- [ ] Test document extraction
- [ ] Test LLM extraction
- [ ] Test search functionality
- [ ] Test authentication

#### Step 10.2: Integration Tests
- [ ] Test full document upload and processing flow
- [ ] Test chat query flow
- [ ] Test multi-language support

#### Step 10.3: API Compatibility
- [ ] Ensure API responses match current frontend expectations
- [ ] Test with existing React frontend
- [ ] Verify all frontend features work

---

### Phase 11: Deployment and DevOps

#### Step 11.1: Containerization
- [ ] Create `Dockerfile`
- [ ] Create `docker-compose.yml` (if using local services)
- [ ] Test container build and run

#### Step 11.2: Environment Configuration
- [ ] Create production `.env` template
- [ ] Set up environment variable management
- [ ] Configure CORS for production

#### Step 11.3: Deployment Options
- [ ] AWS Lambda + API Gateway (serverless)
- [ ] AWS ECS/Fargate (containerized)
- [ ] EC2 instance
- [ ] Heroku, Railway, or similar PaaS

---

## Technical Decisions Needed

### 1. LLM Provider Choice
- **OpenAI**: GPT-4, GPT-3.5-turbo, embeddings API
- **Anthropic**: Claude (good for long documents)
- **Open Source**: Llama 2, Mistral (self-hosted or via API)

### 2. Vector Database Choice
- **ChromaDB**: Open source, easy to set up
- **Pinecone**: Managed service, scalable
- **Weaviate**: Open source, feature-rich
- **PostgreSQL + pgvector**: If already using PostgreSQL

### 3. Document Text Extraction
- **PDF**: PyPDF2, pdfplumber, or pymupdf
- **DOCX**: python-docx
- **Images**: Tesseract OCR or cloud OCR (AWS Textract, Google Vision)

### 4. Web Framework
- **FastAPI**: Modern, async, automatic API docs (recommended)
- **Flask**: Simpler, more traditional

### 5. Database for Metadata
- **PostgreSQL**: Full-featured, supports JSONB
- **MongoDB**: Document-oriented, flexible schema
- **SQLite**: Simple, file-based (good for small deployments)

---

## Migration Checklist Summary

### Backend Services to Create
- [ ] S3 Service (file storage)
- [ ] Document Reader (text extraction)
- [ ] LLM Extractor (CV data extraction)
- [ ] Embedding Service (vector embeddings)
- [ ] Search Service (semantic search)
- [ ] Language Detector
- [ ] Translator
- [ ] Question Processor
- [ ] Answer Generator
- [ ] Authentication Service
- [ ] Data Store Service

### API Endpoints to Create
- [ ] POST `/api/document/upload`
- [ ] POST `/api/chat/answer`
- [ ] GET `/health`
- [ ] (Optional) GET `/api/document/list`
- [ ] (Optional) GET `/api/document/{id}`

### Configuration to Set Up
- [ ] AWS S3 bucket and credentials
- [ ] LLM API keys
- [ ] Database connection (if using)
- [ ] Vector database (if using)
- [ ] JWT secret key
- [ ] CORS settings

### Frontend Updates
- [ ] Update authentication flow
- [ ] Update API endpoints (if URLs change)
- [ ] Test all features

---

## Estimated Timeline

- **Phase 1-2** (Setup & S3): 2-3 days
- **Phase 3** (Document Extraction): 3-5 days
- **Phase 4** (Search): 5-7 days
- **Phase 5** (Language/Translation): 2-3 days
- **Phase 6** (Chat Service): 3-4 days
- **Phase 7** (Authentication): 2-3 days
- **Phase 8-9** (API & Error Handling): 2-3 days
- **Phase 10** (Testing): 3-5 days
- **Phase 11** (Deployment): 2-3 days

**Total Estimated Time**: 24-35 days (depending on complexity and testing depth)

---

## Cost Considerations

### Current Azure Costs (to be replaced)
- Azure Document Intelligence
- Azure Cognitive Search
- Azure Blob Storage
- Azure Text Analytics

### New Costs
- **AWS S3**: ~$0.023/GB storage, minimal request costs
- **LLM API**: 
  - OpenAI GPT-4: ~$0.03/1K input tokens, $0.06/1K output tokens
  - OpenAI Embeddings: ~$0.0001/1K tokens
  - Anthropic Claude: Similar pricing
- **Vector Database**: 
  - Pinecone: Free tier available, then usage-based
  - Self-hosted: Infrastructure costs only
- **Compute**: Depends on deployment choice

### Cost Optimization Tips
- Cache embeddings to avoid regenerating
- Use cheaper models for simple tasks (GPT-3.5-turbo vs GPT-4)
- Batch document processing
- Use local models for simple tasks (language detection)

---

## Next Steps

1. Review and approve this migration plan
2. Make technical decisions (LLM provider, vector DB, etc.)
3. Set up development environment
4. Begin Phase 1 implementation
5. Iterate through phases with testing at each step



