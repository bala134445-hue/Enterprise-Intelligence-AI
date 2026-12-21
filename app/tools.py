import os
from database import get_all_research
from pathlib import Path
from dotenv import load_dotenv
from tavily import TavilyClient

from vector_search import search_documents
from embeddings import create_embeddings
from chunker import split_into_chunks
from pdf_reader import read_pdf


# Load environment variables
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)


# 1. REAL WEB SEARCH
def web_search(query):

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return {
            "tool": "Web Search",
            "error": "TAVILY_API_KEY not found!"
        }

    try:
        client = TavilyClient(api_key=api_key)

        response = client.search(
            query=query,
            search_depth="basic",
            max_results=3
        )

        results = []

        for item in response.get("results", []):
            results.append({
                "title": item.get("title"),
                "url": item.get("url"),
                "content": item.get("content")
            })

        return {
            "tool": "Real Web Search",
            "query": query,
            "results": results
        }

    except Exception as error:
        return {
            "tool": "Web Search",
            "error": str(error)
        }



def knowledge_search(query):

    print("\nKNOWLEDGE BASE SEARCH")

    pdf_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "documents"
        / "AI_Research_Sample.pdf"
    )

    documents = read_pdf(pdf_path)

    if not documents:
        return {
            "tool": "Knowledge Search",
            "results": []
        }

    chunks = split_into_chunks(documents)

    vectors = create_embeddings(chunks)

    results = search_documents(
        query,
        chunks,
        vectors,
        top_k=3
    )

    return {
        "tool": "Semantic Knowledge Search",
        "query": query,
        "results": results
    }



# 3. SQL SEARCH

def sql_search(query):

    if not query.strip().lower().startswith("select"):
        return {
            "tool": "SQL Search",
            "error": "Only SELECT queries are allowed."
        }

    try:
        records = get_all_research()

        return {
            "tool": "SQLite Database Search",
            "query": query,
            "results": records
        }

    except Exception as error:
        return {
            "tool": "SQLite Database Search",
            "error": str(error)
        }


# 4. PDF KNOWLEDGE SEARCH
def pdf_knowledge_search(question):

    pdf_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "documents"
        / "AI_Research_Sample.pdf"
    )

    documents = read_pdf(pdf_path)

    if not documents:
        print("No PDF content available!")
        return

    chunks = split_into_chunks(documents)

    vectors = create_embeddings(chunks)

    print("\nPDF KNOWLEDGE SEARCH")

    search_documents(question, chunks, vectors)


print("RESEARCH AGENT TOOLS LOADED!")
