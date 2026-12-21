
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

import json

from guardrails import validate_question
from tools import (
    web_search,
    knowledge_search,
    sql_search,
    pdf_knowledge_search
)
from memory import save_memory, show_memory


# Create FastAPI application
app = FastAPI(
    title="Enterprise Intelligence Research Agent",
    description="Autonomous Enterprise Research and Intelligence API",
    version="1.0.0"
)


# Request model
class ResearchRequest(BaseModel):
    question: str = Field(
        min_length=5,
        max_length=500
    )


# Collect web citations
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


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Enterprise Research Agent API is running!"
    }


# Main research endpoint
@app.post("/research")
def research(request: ResearchRequest):

    question = validate_question(request.question)

    if not question:
        return {
            "status": "error",
            "message": "Invalid or unsafe research question."
        }

    # Real Web Search
    web_result = web_search(question)

    # Knowledge Search
    knowledge_result = knowledge_search(question)

    # SQL Search
    sql_result = sql_search(
        "SELECT * FROM research"
    )

    # PDF Search
    pdf_knowledge_search(question)

    # Collect citations
    citations = collect_citations(web_result)

    # Prepare response
    result = {
        "question": question,
        "web_search": web_result,
        "knowledge_search": knowledge_result,
        "sql_search": sql_result,
        "citations": citations
    }

    # Save research history
    save_memory(
        question,
        "Research completed successfully."
    )

    return {
        "status": "success",
        "data": result
    }


# SSE Streaming endpoint
@app.post("/research/stream")
async def research_stream(request: ResearchRequest):

    question = validate_question(request.question)

    if not question:
        return {
            "status": "error",
            "message": "Invalid or unsafe research question."
        }

    async def generate():

        # Event 1
        yield "data: " + json.dumps({
            "step": "started",
            "message": "Research started"
        }) + "\n\n"

        # Event 2: Web Search
        web_result = web_search(question)

        yield "data: " + json.dumps({
            "step": "web_search",
            "result": web_result
        }) + "\n\n"

        # Event 3: Knowledge Search
        knowledge_result = knowledge_search(question)

        yield "data: " + json.dumps({
            "step": "knowledge_search",
            "result": knowledge_result
        }) + "\n\n"

        # Event 4: SQL Search
        sql_result = sql_search(
            "SELECT * FROM research"
        )

        yield "data: " + json.dumps({
            "step": "sql_search",
            "result": sql_result
        }) + "\n\n"

        # Event 5: Citations
        citations = collect_citations(web_result)

        yield "data: " + json.dumps({
            "step": "citations",
            "result": citations
        }) + "\n\n"

        # Save Memory
        save_memory(
            question,
            "Research completed successfully."
        )

        # Event 6: Completed
        yield "data: " + json.dumps({
            "step": "completed",
            "message": "Research completed"
        }) + "\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream"
    )
