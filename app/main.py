
from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

import json
from pathlib import Path

from guardrails import validate_question
from tools import (
    web_search,
    knowledge_search,
    sql_search,
    pdf_knowledge_search
)
from memory import save_memory, show_memory


app = FastAPI(
    title="Enterprise Intelligence Research Agent",
    description="Autonomous Enterprise Research and Intelligence API",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Reports directory
REPORTS_DIR = (
    Path(__file__).resolve().parent.parent / "reports"
)


class ResearchRequest(BaseModel):
    question: str = Field(min_length=5, max_length=500)


def collect_citations(web_result):

    citations = []

    if "error" in web_result:
        return citations

    for item in web_result.get("results", []):
        citations.append({
            "title": item.get("title"),
            "url": item.get("url")
        })

    return citations


@app.get("/")
def home():

    return {
        "message": "Enterprise Research Agent API is running!"
    }


@app.post("/research")
def research(request: ResearchRequest):

    question = validate_question(request.question)

    if not question:
        return {
            "status": "error",
            "message": "Invalid or unsafe research question."
        }

    web_result = web_search(question)
    knowledge_result = knowledge_search(question)

    sql_result = sql_search("SELECT * FROM research")

    pdf_result = pdf_knowledge_search(question)

    citations = collect_citations(web_result)

    result = {
        "question": question,
        "web_search": web_result,
        "knowledge_search": knowledge_result,
        "sql_search": sql_result,
        "pdf_search": pdf_result,
        "citations": citations
    }

    save_memory(
        question,
        "Research completed successfully."
    )

    return {
        "status": "success",
        "data": result
    }


@app.post("/research/stream")
async def research_stream(request: ResearchRequest):

    question = validate_question(request.question)

    if not question:
        return {
            "status": "error",
            "message": "Invalid or unsafe research question."
        }

    async def generate():

        yield "data: " + json.dumps({
            "step": "started",
            "message": "Research started"
        }) + "\n\n"

        web_result = web_search(question)

        yield "data: " + json.dumps({
            "step": "web_search",
            "result": web_result
        }) + "\n\n"

        knowledge_result = knowledge_search(question)

        yield "data: " + json.dumps({
            "step": "knowledge_search",
            "result": knowledge_result
        }) + "\n\n"

        sql_result = sql_search("SELECT * FROM research")

        yield "data: " + json.dumps({
            "step": "sql_search",
            "result": sql_result
        }) + "\n\n"

        citations = collect_citations(web_result)

        yield "data: " + json.dumps({
            "step": "citations",
            "result": citations
        }) + "\n\n"

        save_memory(
            question,
            "Research completed successfully."
        )

        yield "data: " + json.dumps({
            "step": "completed",
            "message": "Research completed"
        }) + "\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream"
    )


# Find latest report
def get_latest_report(extension):

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    files = list(REPORTS_DIR.glob(f"*.{extension}"))

    if not files:
        return None

    return max(files, key=lambda file: file.stat().st_mtime)


# Download PDF
@app.get("/download/pdf")
def download_pdf():

    report = get_latest_report("pdf")

    if report is None:
        return {
            "status": "error",
            "message": "No PDF report found."
        }

    return FileResponse(
        path=report,
        filename=report.name,
        media_type="application/pdf"
    )


# Download TXT
@app.get("/download/txt")
def download_txt():

    report = get_latest_report("txt")

    if report is None:
        return {
            "status": "error",
            "message": "No TXT report found."
        }

    return FileResponse(
        path=report,
        filename=report.name,
        media_type="text/plain"
    )
