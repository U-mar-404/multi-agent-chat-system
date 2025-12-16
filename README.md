# Multi-Agent Chat System

A lightweight multi-agent reasoning system demonstrating task decomposition, agent coordination, and memory reuse for academic demonstration purposes.

## System Architecture

### Overview
This project implements a collaborative multi-agent system where specialized agents work together to answer user queries. The system demonstrates:
- **Task Decomposition**: Breaking complex queries into manageable subtasks
- **Agent Coordination**: Structured communication through a central Coordinator
- **Memory Reuse**: Storing and retrieving past interactions for context
- **Traceable Reasoning**: Detailed logging of each agent's decisions

### Agent Roles

1. **Coordinator Agent** (`agents.py`)
   - Routes queries to appropriate specialized agents
   - Orchestrates multi-agent collaboration
   - Manages overall workflow and response synthesis

2. **Research Agent** (`agents.py`)
   - Retrieves information from the knowledge base
   - Simulates web search functionality
   - Returns relevant data based on query keywords

3. **Analysis Agent** (`agents.py`)
   - Processes retrieved information
   - Performs comparative analysis, recommendations, and explanations
   - Synthesizes insights from multiple data sources

4. **Memory Agent** (`agents.py`)
   - Searches past interactions for relevant context
   - Enables the system to learn from previous conversations
   - Uses similarity-based search to find related queries

5. **Query Planner** (`planner.py`)
   - Analyzes query complexity
   - Determines which agents are needed
   - Creates execution plans for the Coordinator

### System Components

- **Main Entry Point** (`main.py`): User interface and system initialization
- **Memory System** (`memory.py`): Persistent storage and retrieval of interactions
- **Knowledge Base** (`knowledge_base.json`): Mock data for research operations

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Docker (optional, for containerized deployment)

### Local Setup

1. **Clone or extract the project files**

2. **Install dependencies** (if any):
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the system**:
   ```bash
   python main.py
   ```

### Docker Setup

1. **Build the Docker image**:
   ```bash
   docker build -t multi-agent-system .
   ```

2. **Run the container**:
   ```bash
   docker run -it multi-agent-system
   ```

   Or use Docker Compose:
   ```bash
   docker-compose up
   ```

## Usage

### Basic Commands

- **Ask a question**: Simply type your query and press Enter
- **View history**: Type `history` to see past queries
- **Exit**: Type `exit` to quit the system

### Example Queries

**Simple Query:**
```
What is Python?
```

**Comparative Query:**
```
Compare Python and JavaScript
```

**Recommendation Query:**
```
What is the best database for web applications?
```

**Multi-step Query:**
```
Tell me about machine learning frameworks and recommend the best one for beginners
```

### Query Flow

1. User submits a query
2. Coordinator receives the query and logs it
3. Memory Agent searches for similar past interactions
4. Query Planner analyzes complexity and determines needed agents
5. Research Agent retrieves relevant data from knowledge base
6. Analysis Agent processes data and generates insights
7. Coordinator returns final answer to user
8. Interaction is stored in memory for future reference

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