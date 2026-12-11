from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama

llm=ChatOllama(
    model="llama3.2:latest",
    temperature=0
)
class AgentState(TypedDict):
    question:str
    answer:str
def ai_node(state:AgentState):
    response=llm.invoke(state["question"])
    
    return{
        "answer":response.content
    }
    
graph_builder=StateGraph(AgentState)
graph_builder.add_node("ai",ai_node)

graph_builder.add_edge(START,"ai")
graph_builder.add_edge("ai",END)

graph=graph_builder.compile()
result=graph.invoke({
    "question":"what is agentic ai",
    "answer":""
})
print(result["answer"])