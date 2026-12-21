
# Enterprise Intelligence AI

An AI-powered Enterprise Research and Intelligence Agent built using Python and FastAPI.

## Features

- Real-time web search using Tavily
- PDF document reading
- PDF text chunking
- Vector-based document search
- Basic prompt injection protection
- Research history with permanent JSON memory
- REST API using FastAPI
- Server-Sent Events (SSE) streaming
- Automated testing using Pytest

## Technology Stack

- Python
- FastAPI
- Pydantic
- Tavily Search API
- PyPDF
- Custom hashing-based vectorizer
- Pytest

## Project Structure

```text
Enterprise-Intelligence-AI/
├── app/
│   ├── main.py
│   ├── agent.py
│   ├── tools.py
│   ├── guardrails.py
│   ├── memory.py
│   ├── pdf_reader.py
│   ├── chunker.py
│   ├── embeddings.py
│   └── vector_search.py
├── data/
│   ├── documents/
│   └── memory.json
├── tests/
│   ├── test_api.py
│   └── test_guardrails.py
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Install dependencies:

```bash
python -m pip install fastapi uvicorn pydantic pypdf tavily-python python-dotenv pytest httpx
```

## Environment Variables

Create `app/.env`:

```env
TAVILY_API_KEY=your_tavily_api_key
```

Never upload API keys to GitHub.

## Run the Application

```bash
python -m uvicorn main:app --app-dir app --reload
```

Open:

http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest tests/ -v
```

## Current Limitations

- Uses a custom hashing-based vectorizer, not a semantic embedding model.
- SQL search is currently a mock implementation.
- Research tools run sequentially; autonomous LLM reasoning is not yet implemented.
- Prompt injection protection uses basic keyword filtering.

## Project Status

Prototype under development.
