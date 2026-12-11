# 🤖 Autonomous Research Agent

An **Agentic AI-powered Autonomous Research Agent** built using **LangGraph, DDGS (DuckDuckGo Search), and Python**. The system uses an agent-based workflow to plan research tasks, search for relevant information from the web, and organize research findings into reports.

## 🚀 Project Overview

The Autonomous Research Agent demonstrates how Agentic AI can automate research activities through multiple specialized agents and workflow orchestration.

Instead of relying on a single LLM response, the system follows a structured workflow involving planning, information retrieval, and research processing.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **LangGraph** – Agent workflow orchestration and state management.
- **DDGS (DuckDuckGo Search)** – Web search and information retrieval.
- **Ollama** – Local LLM integration (if configured in the project).

## 🧠 Key Features

- **Autonomous Research:** Automates research tasks through an agent-based workflow.
- **Planning Agent:** Breaks research requests into manageable tasks.
- **Research Agent:** Searches for relevant information using DDGS.
- **LangGraph Workflow:** Coordinates agent execution and workflow transitions.
- **Information Retrieval:** Collects relevant information from web search.
- **Research Reports:** Organizes research findings into report files.

## 🏗️ Project Architecture

```text
User Research Query
        |
        v
   Planning Agent
        |
        v
   LangGraph Workflow
        |
        v
   Research Agent
        |
        v
  DDGS Web Search
        |
        v
 Information Processing
        |
        v
  Research Report
```

## 📁 Project Structure

```text
autonomous-research-agent/
│
├── documents/
├── reports/
├── research/
├── skills/
├── tools/
│
├── app.py
├── main.py
├── research_agent.py
├── planner_agent.py
├── ollama_graph.py
├── first_graph.py
├── test_search.py
│
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jisha-max/autonomous-research-agent.git
cd autonomous-research-agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

If `requirements.txt` is available:

```bash
pip install -r requirements.txt
```

### 4. Run the Project

Depending on the configured entry point:

```bash
python main.py
```

Or:

```bash
python app.py
```

## 🎯 Project Objective

The objective is to explore Agentic AI concepts by building an autonomous research workflow that can understand research tasks, plan execution, retrieve information, and generate organized research outputs.

## 👩‍
