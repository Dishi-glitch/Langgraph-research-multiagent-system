# 🔬 LangGraph Research Assistant

A multi-agent AI research assistant that transforms a research topic into a structured, cited report through specialized analyst personas, human feedback, parallel research workflows, and web search.

Built using **Python, LangGraph, LangChain, Groq, Tavily, and LangGraph Studio**.

---

## 📌 Overview

Traditional LLM interactions often involve a single model answering a question in one pass. This project explores a more structured approach to research by orchestrating multiple AI agents, each investigating a different perspective of a given topic.

The system generates specialized analyst personas, allows human review, conducts iterative interviews, retrieves relevant web information, and synthesizes the findings into a comprehensive Markdown report.

The goal is to explore how **stateful, multi-agent workflows** can be used to build more structured and controllable AI applications.

---

## ✨ Features

- **Dynamic Analyst Generation** — Creates specialized analyst personas tailored to the research topic.
- **Human-in-the-Loop Review** — Allows users to review, approve, or revise analyst personas before research begins.
- **Multi-Agent Research** — Assigns different research perspectives to specialized analysts.
- **Iterative Interviews** — Analysts ask follow-up questions to explore topics in greater depth.
- **Web Search Integration** — Retrieves relevant information using Tavily.
- **Context-Grounded Responses** — Uses retrieved context to generate answers and reduce unsupported claims.
- **Parallel Execution** — Runs multiple analyst interview workflows concurrently using LangGraph.
- **Research Section Generation** — Converts individual analyst findings into focused research sections.
- **Report Synthesis** — Combines findings into a unified research report.
- **Citation Support** — Includes source references throughout the generated report.
- **LangGraph Studio** — Visualizes and interacts with the graph workflow during development.

---

## 🏗️ Architecture

The research workflow is organized as a graph of interconnected nodes, with conditional routing, human intervention, and parallel execution.

```mermaid
flowchart TD
    A[Research Topic] --> B[Generate Analyst Personas]
    B --> C[Human Review]
    C -->|Feedback| B
    C -->|Approve| D[Parallel Analyst Interviews]

    D --> E[Generate Question]
    E --> F[Web Search with Tavily]
    F --> G[Generate Context-Grounded Answer]
    G --> H{Interview Complete?}

    H -->|Continue| E
    H -->|Complete| I[Write Analyst Section]

    I --> J[Collect Research Sections]
    J --> K[Generate Introduction]
    J --> L[Synthesize Main Report]
    J --> M[Generate Conclusion]

    K --> N[Assemble Final Report]
    L --> N
    M --> N

    N --> O[Cited Markdown Research Report]
```

---

## ⚙️ Workflow

### 1. Research Topic Input

The workflow begins with a research topic and the desired number of analyst personas.

### 2. Analyst Persona Generation

The LLM generates a team of analysts with different expertise, roles, affiliations, and research focus areas to provide complementary perspectives.

### 3. Human Review

The graph pauses for human feedback. Analysts can be approved or revised based on the feedback provided.

### 4. Parallel Research Interviews

Once approved, the research workflow launches analyst interviews in parallel.

Each analyst:

- Conducts an iterative interview.
- Generates questions based on the conversation.
- Searches the web for relevant information using Tavily.
- Uses retrieved context to generate grounded answers.
- Continues the interview until sufficient information has been gathered.

### 5. Research Section Generation

Each analyst's interview and supporting research are converted into a focused research section with citations.

### 6. Report Synthesis

The individual research sections are combined into a cohesive report, with an introduction, synthesized findings, conclusion, and consolidated sources.

### 7. Final Output

The workflow produces a structured Markdown research report containing the findings and supporting references.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Graph-based workflow orchestration, state management, routing, parallel execution, and human-in-the-loop workflows |
| LangChain | LLM integration, messages, prompts, and structured outputs |
| Groq | LLM inference provider powering analyst generation, interviews, and report synthesis |
| OpenAI GPT-OSS 120B | Language model accessed through Groq for research and report generation |
| Tavily | Web search and research retrieval |
| Pydantic | Structured data validation and analyst schemas |
| LangGraph Studio | Visualizing, debugging, and interacting with the graph |

---

## 🧠 Concepts Explored

This project explores practical AI engineering concepts, including:

- Graph-based agent orchestration
- Stateful workflows
- Typed state schemas
- Conditional routing
- Reducers and state updates
- Parallel execution
- Human-in-the-loop workflows
- Structured LLM outputs
- Tool calling and web search
- Context-grounded generation
- Multi-agent collaboration
- Prompt engineering
- Research synthesis
- Citation-aware generation

---

## 📂 Project Structure

```text
Langgraph-research-multiagent-system/
│
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── answering_questions.py
│   ├── deep_agent.py
│   │
│   └── utils/
│       ├── __init__.py
│       ├── edges.py
│       ├── models.py
│       ├── nodes.py
│       ├── objects.py
│       ├── prompts.py
│       ├── states.py
│       └── tools.py
│
├── .gitignore
├── langgraph.json
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python
- Groq API key
- Tavily API key
- Git
- uv
- LangGraph CLI

### 1. Clone the repository

```bash
git clone https://github.com/Dishi-glitch/Langgraph-research-multiagent-system.git
cd Langgraph-research-multiagent-system
```

### 2. Install dependencies

Install [uv](https://docs.astral.sh/uv/) if you haven't already.

```bash
uv sync
```

This installs the dependencies defined in `pyproject.toml` and uses the lockfile to maintain reproducible dependency versions.

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never commit your `.env` file or expose API keys publicly.

### 4. Run LangGraph

Start the LangGraph development server:

```bash
uv run langgraph dev
```

Open LangGraph Studio through the development server to inspect, visualize, and interact with the research graph.

---

## 📄 Example Output

The assistant is designed to produce reports structured around:

- Research introduction
- Synthesized insights
- Findings from multiple perspectives
- Supporting citations
- Consolidated source list
- Conclusion

The final report is generated in Markdown format.

---

## 🔮 Future Improvements

Potential improvements planned for the project:

- Citation verification and source validation
- Research quality evaluation
- Analyst persona diversity evaluation
- Source credibility assessment
- Token usage and cost tracking
- Improved error handling and retry mechanisms
- Report quality benchmarking
- UI for configuring and reviewing research workflows

---

## 🎯 Project Objective

The objective of this project is to gain hands-on experience building agentic AI applications beyond simple LLM chains and chatbots.

It focuses on understanding how multiple agents, tools, state, human feedback, parallel execution, and synthesis can be orchestrated into a structured research workflow using LangGraph.

---

## 👩‍💻 Author

**Dishi Neekhra**  
B.Tech IT | Aspiring AI/ML Engineer

GitHub: [Dishi-glitch](https://github.com/Dishi-glitch)

---

*Built as a hands-on learning project exploring multi-agent systems, LangGraph orchestration, and AI research workflows.*
