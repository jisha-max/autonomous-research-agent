from ddgs import DDGS
from langchain_ollama import ChatOllama#connect to local ollama


llm=ChatOllama(
    model="llama3.2:latest",
    temperature=0
)

def search_web(query):

    try:
        results = DDGS().text(
            query,
            max_results=5,
            backend="bing"
        )

        structured_results = []

        for result in results:
            structured_results.append({
                "title": result["title"],
                "url": result["href"],
                "content": result["body"]
            })

        return structured_results

    except Exception as e:
        print("Search error:", e)
        return []


#results=search_web("what is Agentic ai")

#for result in results:
  #  print(result)

    

def analyze_research(results):

    if not results:
        return "No search results available. Please try again."

    context = ""

    for result in results:
        context += f"""
        Title: {result["title"]}
        URL: {result["url"]}
        Content: {result["content"]}
        """

    # Create prompt AFTER the loop
    prompt = f"""
    You are a research analyst.

    Analyze the following search results.
    Give a clear and simple research summary.

    Use only the information provided.

    Search Results:
    {context}
    """

    response = llm.invoke(prompt)

    return response.content

if __name__ == "__main__":

    query = "What is Agentic AI?"

    print("\nSearching the web...")

    results = search_web(query)

    print("\nSearch Results:")

    for result in results:
        print("\nTitle:", result["title"])
        print("URL:", result["url"])
        print("Content:", result["content"])

    print("\nAnalyzing research results...")

    summary = analyze_research(results)

    print("\n========== RESEARCH SUMMARY ==========")
    print(summary)
