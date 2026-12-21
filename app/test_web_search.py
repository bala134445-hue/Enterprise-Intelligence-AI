
from tools import web_search

question = "Latest developments in Artificial Intelligence"

print("\nTESTING REAL WEB SEARCH...")

result = web_search(question)

if "error" in result:
    print("ERROR:", result["error"])
else:
    print("\nWEB SEARCH SUCCESSFUL!")
    print("Question:", result["query"])

    for i, item in enumerate(result["results"], start=1):
        print(f"\nResult {i}")
        print("Title:", item["title"])
        print("URL:", item["url"])
        print("Content:", item["content"][:300])
