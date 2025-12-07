# HR Helper Python Backend

Python backend for HR CV matching and chatbot application. This is a migration from the C# .NET Azure-based implementation to a Python-based solution using AWS S3 and LLM services.

## Features

- **Document Upload**: Upload CV documents to S3
- **LLM-based Extraction**: Extract structured data from CVs using LLM
- **Semantic Search**: Search candidates using vector embeddings
- **Multi-language Support**: Detect and translate CV data
- **Chat Interface**: Process natural language queries about candidates

## Project Structure

```
hr-helper-python/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration management
│   ├── api/
│   │   ├── routes/
│   │   │   ├── document.py  # Document upload endpoints
│   │   │   ├── chat.py       # Chat/QA endpoints
│   │   │   └── health.py     # Health check
│   ├── services/
│   │   ├── s3_service.py           # AWS S3 operations
│   │   ├── document_reader.py       # Text extraction from documents
│   │   ├── llm_extractor.py        # LLM-based CV data extraction
│   │   ├── search_service.py       # Candidate search
│   │   ├── question_processor.py   # Query understanding
│   │   ├── answer_generator.py      # Response formatting
│   │   ├── language_detector.py    # Language detection
│   │   ├── translator.py            # Translation service
│   │   ├── data_store.py            # Database operations
│   │   └── auth_service.py          # Authentication
│   └── utils/
│       └── logger.py         # Logging configuration
├── tests/                   # Test files
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore
└── README.md

```

## Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy `.env.example` to `.env` and fill in your configuration:

```bash
cp .env.example .env
```

Required configuration:
- AWS credentials (S3 bucket)
- OpenAI API key
- JWT secret key

### 4. Run the Application

```bash
uvicorn app.main:app --reload --port 5000
```

The API will be available at `http://localhost:5000`

API documentation: `http://localhost:5000/docs`

## API Endpoints

### Health Check
- `GET /health` - Health check endpoint

### Document Management
- `POST /api/document/upload` - Upload and process CV document
- `POST /api/document/extract-data` - Extract data from S3 documents

### Chat
- `POST /api/chat/answer` - Process chat query and return answers

## Migration Status

This project is a migration from the C# .NET Azure-based implementation. See `MIGRATION_PLAN.md` in the parent directory for detailed migration steps.

### Completed
- ✅ Project structure
- ✅ Basic FastAPI setup
- ✅ Configuration management
- ✅ Service modules structure
- ✅ API routes structure

### In Progress
- ⏳ S3 service implementation
- ⏳ LLM extraction implementation
- ⏳ Search service implementation
- ⏳ Integration testing

## Development

### Running Tests

```bash
pytest tests/
```

### Code Style

This project follows PEP 8 style guidelines.

## License

[Your License Here]


