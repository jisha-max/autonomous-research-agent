
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from planner_agent import planner_node
from research_agent import search_web, analyze_research


# STEP 1: Define shared state
class AgentState(TypedDict):
    question: str
    plan: str
    research_results: list
    summary: str


# STEP 2: Create Planner Node
def planner_node_main(state: AgentState):

    print("\nCreating Research Plan...")

    result = planner_node(state)

    print("\nResearch Plan:")
    print(result["plan"])

    return {
        "plan": result["plan"]
    }


# STEP 3: Create Research Node

def research_node_main(state: AgentState):

    print("\nSearching the Web...")

    query = state["question"]

    results = search_web(query)

    if not results:
        return {
            "research_results": [],
            "summary": "Web search failed. Please try again."
        }

    print("\nSearch Results:")

    for result in results:
        print(result["title"])

    print("\nAnalyzing Research...")

    summary = analyze_research(results)

    return {
        "research_results": results,
        "summary": summary
    }


# STEP 4: Build LangGraph
graph_builder = StateGraph(AgentState)

# Register nodes
graph_builder.add_node("planner", planner_node_main)
graph_builder.add_node("researcher", research_node_main)

# Connect nodes
graph_builder.add_edge(START, "planner")
graph_builder.add_edge("planner", "researcher")
graph_builder.add_edge("researcher", END)

# Compile graph
graph = graph_builder.compile()


# STEP 5: Execute the workflow
if __name__ == "__main__":

    initial_state = {
        "question": "Research Agentic AI and explain its applications",
        "plan": "",
        "research_results": [],
        "summary": ""
    }

    print("\n========== AUTONOMOUS RESEARCH AGENT ==========")

    result = graph.invoke(initial_state)

    print("\n========== FINAL RESEARCH SUMMARY ==========")
    print(result["summary"])
