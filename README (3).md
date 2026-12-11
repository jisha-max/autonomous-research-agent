# Autonomous Research Agent

An Agentic AI project designed to explore autonomous research workflows. The project is organized into Python modules for the application, research agent, planning agent, graph-based workflows, and supporting tools.

> **Note:** Update the setup commands, model/provider details, and usage examples below to match the implementation in your project before publishing the repository.

## Project Structure

```text
autonomous-research-agent/
├── documents/          # Documents used or produced by the project
├── reports/            # Research reports
├── research/           # Research-related files
├── skills/             # Agent skills or task definitions
├── tools/              # Supporting tools
├── app.py              # Application entry point
├── main.py             # Main execution module
├── research_agent.py   # Research agent implementation
├── planner_agent.py    # Planning agent implementation
├── ollama_graph.py     # Ollama / graph workflow module
├── first_graph.py      # Graph workflow example
├── test_search.py      # Search-related tests
└── README.md
```

## Overview

The repository contains components for experimenting with an autonomous research-agent workflow, including:

- Research-agent logic.
- Planning-agent logic.
- Graph-based workflow experiments.
- An Ollama-related graph module.
- Supporting tools, skills, documents, and report folders.

## Requirements

- Python 3.10 or later (adjust if your project uses a different version).
- Git.
- Any model runtime, API credentials, and Python packages required by the implementation.

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-github-username>/autonomous-research-agent.git
   cd autonomous-research-agent
   ```

2. Create and activate a virtual environment:

   **Windows (Command Prompt):**

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS / Linux:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies.

   If the repository contains a `requirements.txt` file:

   ```bash
   pip install -r requirements.txt
   ```

   If it does not, create one containing the packages used by the project before sharing the repository.

4. Configure required environment variables or local model settings. Do not commit API keys, passwords, or private credentials.

## Running the Project

Check the entry point and configuration used by your implementation. For example, if `app.py` is the application entry point:

```bash
python app.py
```

If the project is run through `main.py` instead:

```bash
python main.py
```

Use the command that matches your actual application workflow.

## Testing

Run the search test module, if it is configured as a standalone test script:

```bash
python test_search.py
```

## Security

- Keep secrets and API keys in a local `.env` file or another secure configuration method.
- Add `.env`, virtual environments, and Python cache files to `.gitignore`.
- Review documents and reports before making the repository public to ensure they do not contain private information.

## Future Improvements

- Document the complete agent workflow and architecture.
- Add dependency versions in `requirements.txt`.
- Include example inputs and outputs.
- Add automated tests and usage examples.

## Author

**Jisha John**

GitHub: [jisha-max](https://github.com/jisha-max)
