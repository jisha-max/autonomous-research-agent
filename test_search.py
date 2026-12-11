
from ddgs import DDGS

try:
    results = DDGS().text(
        "Agentic AI",
        max_results=5,
        backend="bing"
    )

    print("\nSearch Results:")

    for result in results:
        print("\nTitle:", result["title"])
        print("URL:", result["href"])

except Exception as e:
    print("Search Error:", e)
