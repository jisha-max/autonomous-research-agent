
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama


# 1. Connect to local Ollama model
llm = ChatOllama(
    model="llama3.2:latest",
    temperature=0
)


# 2. Define the Agent State
class AgentState(TypedDict):
    question: str
    plan: str


# 3. Create Planner Node
def planner_node(state: AgentState):

    prompt = f"""
    You are a research planning assistant.

    Create a step-by-step research plan for this question:

    {state['question']}

    Give five clear research steps.
    """

    response = llm.invoke(prompt)

    return {
        "plan": response.content
    }


# 4. Create LangGraph Workflow
graph_builder = StateGraph(AgentState)

graph_builder.add_node("planner", planner_node)

graph_builder.add_edge(START, "planner")
graph_builder.add_edge("planner", END)


# 5. Compile the Graph
graph = graph_builder.compile()


# 6. Run the Planner Independently
if __name__ == "__main__":

    result = graph.invoke({
        "question": "Research Agentic AI and explain its applications",
        "plan": ""
    })

    print("\n========== RESEARCH PLAN ==========")
    print(result["plan"])
