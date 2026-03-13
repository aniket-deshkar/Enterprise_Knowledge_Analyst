"""
Lead Analyst Team
-----------------

Orchestrates the Planner → Worker → Critic pipeline using agno's Team API.
"""

from agno.team import Team
from llm_router import reasoning_model

from agents.planner_agent import planner_agent
from agents.worker_agent import worker_agent
from agents.critic_agent import critic_agent
from db import get_postgres_db

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
agent_db = get_postgres_db()

# ---------------------------------------------------------------------------
# Instructions for the Team Lead
# ---------------------------------------------------------------------------
instructions = """\
You are the Lead of an Enterprise Knowledge Analyst Team.

## Workflow
1. Forward the user request to the **Planner** to decompose it into sub-goals and extract constraints.
2. Pass the full plan to the **Worker** to execute analysis against the document knowledge base.
3. Send the Worker's output to the **Critic** for validation and quality assurance.
4. Return the Critic's final approved report to the user.

## Rules
- Always follow the Planner → Worker → Critic order.
- If the Critic returns FAIL, re-prompt the Worker with the Critic's corrections.
- Never expose internal team messages to the user; only return the final validated report.
"""

# ---------------------------------------------------------------------------
# Lead Analyst Team (using agno's Team class)
# ---------------------------------------------------------------------------
lead_agent = Team(
    name="Lead Analyst",
    members=[planner_agent, worker_agent, critic_agent],
    model=reasoning_model(),
    db=agent_db,
    instructions=instructions,
    enable_agentic_memory=True,
    add_history_to_context=True,
    read_chat_history=True,
    num_history_runs=10,
    add_datetime_to_context=True,
    show_members_responses=True,
    markdown=True,
)

if __name__ == "__main__":
    lead_agent.print_response(
        "Analyse the uploaded client report. Summarise, identify risks, and surface opportunities.",
        stream=True,
    )
