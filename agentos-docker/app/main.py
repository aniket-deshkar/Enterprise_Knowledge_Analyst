"""
AgentOS — Enterprise Knowledge Analyst
---------------------------------------

Entry point for the Enterprise Knowledge Analyst AgentOS.

Pattern: Planner → Worker → Critic, managed by the Lead Agent.

Run:
    python -m app.main
"""

from os import getenv
from pathlib import Path

from agno.os import AgentOS
from agno.team import Team  # noqa: F401

from agents.lead_agent import lead_agent
from agents.planner_agent import planner_agent
from agents.worker_agent import worker_agent
from agents.critic_agent import critic_agent
from db import get_postgres_db

# ---------------------------------------------------------------------------
# Create AgentOS
# ---------------------------------------------------------------------------
runtime_env = getenv("RUNTIME_ENV", "prd")
scheduler_base_url = "http://127.0.0.1:8000" if runtime_env == "dev" else getenv("AGENTOS_URL")

agent_os = AgentOS(
    name="Enterprise Knowledge Analyst",
    tracing=True,
    scheduler=True,
    scheduler_base_url=scheduler_base_url,
    db=get_postgres_db(),
    teams=[lead_agent],
    agents=[planner_agent, worker_agent, critic_agent],
    config=str(Path(__file__).parent / "config.yaml"),
)

app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(
        app="main:app",
        reload=(runtime_env == "dev"),
    )

