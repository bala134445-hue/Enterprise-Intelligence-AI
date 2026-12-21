
from tools import web_search, knowledge_search, sql_search
from guardrails import validate_question
from memory import save_memory, show_memory
from pdf_report import generate_pdf_report
from summary_generator import generate_executive_summary

from pathlib import Path
from datetime import datetime


# ==========================================
# 1. AUTONOMOUS TOOL SELECTION
# ==========================================

def decide_tools(question):

    text = question.lower()
    selected_tools = []

    latest_words = [
        "latest", "current", "recent", "today", "news", "2026"
    ]

    if any(word in text for word in latest_words):
        selected_tools.append("web")

    document_words = [
        "document", "pdf", "according to",
        "in my files", "from the pdf"
    ]

    if any(word in text for word in document_words):
        selected_tools.append("knowledge")

    database_words = [
        "previous research", "research history",
        "database", "saved research"
    ]

    if any(word in text for word in database_words):
        selected_tools.append("sql")

    if not selected_tools:
        selected_tools = ["web", "knowledge"]

    return selected_tools


# ==========================================
# 2. WEB SEARCH WITH RETRY
# ==========================================

def web_search_with_retry(question, max_attempts=2):

    print("\n========== WEB SEARCH WITH RETRY ==========")

    for attempt in range(1, max_attempts + 1):

        print(f"\nWeb Search Attempt: {attempt}/{max_attempts}")

        try:
            result = web_search(question)

            if "error" in result:
                print("Search failed:", result["error"])
                continue

            if not result.get("results"):
                print("No results found. Retrying...")
                continue

            print("Web Search Successful!")
            return result

        except Exception as error:
            print("Search Error:", error)

    return {
        "tool": "Real Web Search",
        "error": "Search failed after 2 attempts.",
        "results": []
    }


# ==========================================
# 3. RESULT EVALUATION
# ==========================================

def evaluate_results(research_results):

    print("\n========== RESULT EVALUATION ==========")

    successful_tools = 0
    total_tools = len(research_results)

    for tool_name, result in research_results.items():

        if "error" in result:
            print(tool_name, "FAILED")
            continue

        results = result.get("results", [])

        if results:
            print(tool_name, "SUCCESS")
            print("Results found:", len(results))
            successful_tools += 1
        else:
            print(tool_name, "NO RESULTS")

    if total_tools == 0:
        score = 0
    else:
        score = (successful_tools / total_tools) * 100

    print("\nTool Coverage Score:", f"{score:.1f}%")

    return score


# ==========================================
# 4. TXT REPORT GENERATOR
# ==========================================

def generate_report(
    question,
    research_results,
    quality_score,
    executive_summary
):

    print("\n========== GENERATING TXT REPORT ==========")

    report = []

    report.append("=" * 60)
    report.append("ENTERPRISE INTELLIGENCE AI")
    report.append("AUTONOMOUS RESEARCH REPORT")
    report.append("=" * 60)

    report.append(f"\nResearch Question: {question}")

    report.append(
        "\nGenerated At: "
        + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    # Executive Summary
    report.append("\n\n1. EXECUTIVE SUMMARY")
    report.append("-" * 40)
    report.append(executive_summary)

    # Web findings
    report.append("\n\n2. WEB RESEARCH FINDINGS")
    report.append("-" * 40)

    web_data = research_results.get("web", {})

    if web_data.get("error"):
        report.append("Web search failed: " + str(web_data["error"]))
    else:
        web_items = web_data.get("results", [])

        if not web_items:
            report.append("No web results available.")

        for index, item in enumerate(web_items, start=1):

            report.append(f"\nFinding {index}")
            report.append("Title: " + item.get("title", "Unknown"))
            report.append("URL: " + item.get("url", "Unavailable"))
            report.append(
                "Information: " + item.get("content", "No content")
            )

    # PDF findings
    report.append("\n\n3. PDF KNOWLEDGE FINDINGS")
    report.append("-" * 40)

    pdf_data = research_results.get("knowledge", {})

    if pdf_data.get("error"):
        report.append("PDF search failed: " + str(pdf_data["error"]))
    else:
        pdf_items = pdf_data.get("results", [])

        if not pdf_items:
            report.append("No PDF results available.")

        for index, item in enumerate(pdf_items, start=1):

            report.append(f"\nFinding {index}")
            report.append("Source: " + str(item.get("source", "Unknown")))
            report.append("Page: " + str(item.get("page", "Unknown")))
            report.append(
                "Similarity: " + str(item.get("similarity", "Unknown"))
            )
            report.append(
                "Content: " + item.get("content", "No content")
            )

    # Database findings
    if "sql" in research_results:

        report.append("\n\n4. DATABASE FINDINGS")
        report.append("-" * 40)

        sql_data = research_results["sql"]

        if sql_data.get("error"):
            report.append("Database error: " + str(sql_data["error"]))
        else:
            report.append(
                "Database records found: "
                + str(len(sql_data.get("results", [])))
            )

    # Evaluation
    report.append("\n\n5. RESEARCH EVALUATION")
    report.append("-" * 40)

    report.append(f"Tool Coverage Score: {quality_score:.1f}%")

    report.append(
        "\nNote: Tool coverage measures whether selected tools "
        "returned results. It does not verify factual accuracy."
    )

    report.append("\n" + "=" * 60)
    report.append("END OF REPORT")
    report.append("=" * 60)

    final_report = "\n".join(report)

    # Save TXT
    project_folder = Path(__file__).resolve().parent.parent
    report_folder = project_folder / "reports"

    report_folder.mkdir(parents=True, exist_ok=True)

    filename = (
        "research_report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".txt"
    )

    report_path = report_folder / filename

    report_path.write_text(final_report, encoding="utf-8")

    print("\nTXT REPORT GENERATED SUCCESSFULLY!")
    print("TXT Location:", report_path)

    return final_report


# ==========================================
# 5. MAIN RESEARCH AGENT
# ==========================================

def run_research_agent(question):

    print("\n========== AUTONOMOUS RESEARCH AGENT ==========")

    # Step 1: Validate
    question = validate_question(question)

    if not question:
        print("Research stopped. Invalid question.")
        return

    # Step 2: Select tools
    selected_tools = decide_tools(question)

    print("\nAGENT DECISION:")
    print("Selected tools:", selected_tools)

    # Step 3: Execute tools
    research_results = {}

    if "web" in selected_tools:

        print("\n1. WEB SEARCH")

        web_result = web_search_with_retry(question)
        research_results["web"] = web_result

        if "error" in web_result:
            print("Web Search Error:", web_result["error"])
        else:
            for i, item in enumerate(
                web_result.get("results", []), start=1
            ):
                print(f"\n[{i}] {item.get('title', 'Unknown')}")
                print("URL:", item.get("url", "Unavailable"))
                print("Information:", item.get("content", "")[:300])

    if "knowledge" in selected_tools:

        print("\n2. SEMANTIC KNOWLEDGE SEARCH")

        try:
            knowledge_result = knowledge_search(question)

        except Exception as error:
            knowledge_result = {
                "tool": "Knowledge Search",
                "error": str(error),
                "results": []
            }

        research_results["knowledge"] = knowledge_result

        print(knowledge_result.get("results", []))

    if "sql" in selected_tools:

        print("\n3. DATABASE SEARCH")

        try:
            sql_result = sql_search("SELECT * FROM research")

        except Exception as error:
            sql_result = {
                "tool": "Database Search",
                "error": str(error),
                "results": []
            }

        research_results["sql"] = sql_result

        print(sql_result.get("results", []))

    # Step 4: Evaluate results
    quality_score = evaluate_results(research_results)

    # Step 5: Generate executive summary
    executive_summary = generate_executive_summary(
        question,
        research_results
    )

    print("\n========== EXECUTIVE SUMMARY ==========")
    print(executive_summary)

    # Step 6: Generate TXT report
    final_report = generate_report(
        question,
        research_results,
        quality_score,
        executive_summary
    )

    # Step 7: Generate PDF report
    print("\n========== GENERATING PDF REPORT ==========")

    pdf_path = generate_pdf_report(
        question,
        research_results,
        quality_score,
        executive_summary
    )

    # Step 8: Save memory
    save_memory(
        question,
        (
            "Research tools executed: "
            + ", ".join(selected_tools)
            + f". Tool Coverage Score: {quality_score:.1f}%"
        )
    )

    # Step 9: Display memory
    show_memory()

    print("\nTOOLS EXECUTED:", selected_tools)
    print("\nTXT REPORT GENERATED")
    print("PDF REPORT:", pdf_path)

    print("\n========== RESEARCH COMPLETE ==========")

    return {
        "results": research_results,
        "quality_score": quality_score,
        "executive_summary": executive_summary,
        "report": final_report,
        "pdf_path": pdf_path
    }


# ==========================================
# 6. PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":

    question = input("\nEnter research question: ")

    run_research_agent(question)
