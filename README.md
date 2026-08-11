# Enterprise Knowledge Analyst Agent

A multi-agent system built to deeply analyze internal documentation, corporate knowledge bases, and enterprise data streams. 

## Problem Statement

Enterprise knowledge is usually distributed across policies, reports, internal documentation, and continuously changing data sources. Analysts spend significant time locating relevant material, comparing documents, and checking whether a summary is supported by evidence. A single general-purpose chatbot can miss conflicting facts or produce unsupported conclusions, so this project explores a team of specialized agents for extraction, synthesis, fact checking, and stateful analysis.


## System Capabilities

- **Agentic Team (`agent_team.py`)**: Utilizes a collaborative swarm of specialized agents (extractors, summarizers, and fact-checkers) to process queries.
- **Memory Management (`memory_manager.py`)**: Stateful memory retention for ongoing conversational context.
- **Local Deployment (`agentos-docker`)**: Configured for rapid, containerized deployment using AgentOS.

## Usage

```bash
python -m venv .venv
source .venv/bin/activate
pip install <dependencies>
```

Run the application via the provided CLI interface:
```bash
python cli.py --help
```

*This project demonstrates advanced team-based agent architecture, memory persistence, and orchestration.*
