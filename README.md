# Enterprise Knowledge Analyst Agent

A multi-agent system built to deeply analyze internal documentation, corporate knowledge bases, and enterprise data streams. 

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
