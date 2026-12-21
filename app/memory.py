
import json
from pathlib import Path

MEMORY_FILE = Path(__file__).resolve().parent.parent / "data" / "memory.json"


def load_memory():
    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


conversation_history = load_memory()


def save_memory(question, result):
    conversation_history.append({
        "question": question,
        "result": result
    })

    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(conversation_history, file, indent=4)

    print("PERMANENT MEMORY SAVED!")


def show_memory():
    print("\n========== RESEARCH MEMORY ==========")

    if not conversation_history:
        print("No previous research found.")
        return

    for i, item in enumerate(conversation_history, start=1):
        print(f"\nResearch {i}")
        print("Question:", item["question"])
        print("Result:", item["result"])
