
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1. Define the state
class AgentState(TypedDict):
    message: str

# 2. Create a node
def greeting_node(state: AgentState):
    print("Agent is working...")
    
    return {
        "message": "Hello! Welcome to LangGraph Agentic AI."
    }

# 3. Create the graph
graph_builder = StateGraph(AgentState)

# 4. Add node
graph_builder.add_node("greeting", greeting_node)

# 5. Connect nodes
graph_builder.add_edge(START, "greeting")
graph_builder.add_edge("greeting", END)

# 6. Compile graph
graph = graph_builder.compile()

# 7. Execute graph
result = graph.invoke({"message": "Start"})
print(result)
