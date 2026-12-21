
from database import save_research, get_all_research


def save_memory(question, result):

    save_research(question, result)

    print("PERMANENT MEMORY SAVED TO SQLITE!")


def show_memory():

    print("\n========== RESEARCH MEMORY ==========")

    records = get_all_research()

    if not records:
        print("No previous research found.")
        return

    for i, item in enumerate(records, start=1):

        print(f"\nResearch {i}")
        print("Question:", item["question"])
        print("Result:", item["result"])
        print("Created:", item["created_at"])
