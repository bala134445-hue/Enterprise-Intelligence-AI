
from tools import web_search, knowledge_search, sql_search
from tools import pdf_knowledge_search
from guardrails import validate_question
from memory import save_memory, show_memory


def run_research_agent(question):

    print("\n========== RESEARCH AGENT ==========")

    # Step 1: Validate question
    question = validate_question(question)

    if not question:
        print("Research stopped. Invalid question.")
        return

 
    # Step 2: Real Web Search with Sources
    print("\n1. REAL WEB SEARCH")

    web_result = web_search(question)

    if "error" in web_result:
        print("Web Search Error:", web_result["error"])
    else:
        print("\nWEB SOURCES:")

        for i, item in enumerate(web_result["results"], start=1):
            print(f"\n[{i}] {item['title']}")
            print("Source URL:", item["url"])
            print("Information:", item["content"][:300])


    # Step 3: Knowledge Search
    print("\n2. KNOWLEDGE SEARCH")
    knowledge_result = knowledge_search(question)
    print(knowledge_result["results"])

    # Step 4: SQL Search
    print("\n3. SQL SEARCH")
    sql_result = sql_search("SELECT * FROM research")
    print(sql_result["results"])

    # Step 5: PDF Knowledge Search
    print("\n4. PDF KNOWLEDGE SEARCH")
    pdf_knowledge_search(question)

    # Step 6: Save Memory
    save_memory(
        question,
        "Research completed successfully."
    )

    # Step 7: Show Memory
    show_memory()

    print("\n========== RESEARCH COMPLETE ==========")


if __name__ == "__main__":

    question = input("\nEnter research question: ")

    run_research_agent(question)
