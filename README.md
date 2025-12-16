# Multi-Agent Mission Control

A minimal, rubric-aligned **multi-agent chat prototype** where a **Coordinator** plans and orchestrates three specialized agents (**Research, Analysis, Memory**) to answer user questions with **traceable collaboration** and **context-aware memory reuse**.

This project is designed for academic demonstration of:
- Agent role separation  
- Inter-agent coordination  
- Structured memory with retrieval  
- Adaptive routing based on task complexity  
- Transparent reasoning and execution traces  

---

## What This System Does

When a user submits a query, the system behaves like a coordinated team:

1. The **Coordinator** inspects the query and determines its complexity.
2. The **Memory Agent** checks whether similar topics were discussed earlier.
3. The **Research Agent** retrieves relevant information from a mock knowledge base.
4. The **Analysis Agent** reasons over retrieved data and produces insights.
5. The **Coordinator** synthesizes the final response and stores useful findings in memory.

This design emphasizes **explainability and collaboration** instead of single-step answers.

---

## Agent Roles and Responsibilities

### Coordinator / Manager
**Files:** `planner.py`, `agents.py`, `agents_ui.py`

- Receives user queries
- Determines task complexity
- Plans agent execution order
- Handles dependencies and fallbacks
- Merges outputs into a final response
- Updates system memory with learned information

---

### Research Agent
**Files:** `agents.py`, `agents_ui.py`

- Searches a mock knowledge base (`knowledge_base.json`)
- Simulates information retrieval
- Returns structured findings with source metadata
- Provides confidence scores for retrieved data

---

### Analysis Agent
**Files:** `agents.py`, `agents_ui.py`

- Performs reasoning and comparisons
- Generates summaries, recommendations, and trade-offs
- Transforms raw facts into actionable insights
- Assigns confidence to analytical conclusions

---

### Memory Agent
**Files:** `memory.py`

- Stores conversation history and learned facts
- Retrieves past discussions using similarity-based search
- Prevents redundant work on repeated topics
- Enables context-aware follow-up queries

---

## Memory Design

The system uses a lightweight persistent memory mechanism based on JSON storage.

Each memory entry conceptually includes:
- Timestamp
- Topics and keywords
- Source and provenance
- Agent name
- Confidence score
- Query–response pair

**Key files:**
- `memory_storage.json` — persistent memory (generated at runtime)
- `memory.py` — memory management and retrieval logic

---

## Traceability and Reasoning

Each interaction generates a trace showing:
- Which agents were activated
- The execution plan
- Agent-level outputs
- Confidence and fallback decisions

This makes system behavior easy to audit and explain during evaluation.

---

## How to Run the System

### Option 1: Console Mode

Install dependencies:
```bash
pip install -r requirements.txt


## Project Structure

```
multi-agent-system/
├── main.py                 # Entry point and user interface
├── agents.py               # All agent class implementations
├── planner.py              # Query planning logic
├── memory.py               # Memory management system
├── knowledge_base.json     # Mock factual data
├── memory_storage.json     # Stored interactions (created at runtime)
├── requirements.txt        # Python dependencies
├── Dockerfile              # Container definition
├── docker-compose.yml      # Container orchestration
├── README.md               # This file
└── outputs/                # Test scenario outputs
    ├── scenario1.txt
    ├── scenario2.txt
    └── scenario3.txt