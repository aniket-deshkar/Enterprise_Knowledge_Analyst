"""
Worker Agent
------------

Executes the Planner's sub-goals by querying the document knowledge base.
Model is selected automatically by llm_router.worker_model() based on available API keys.

Run:
    python -m agents.worker_agent
"""

from agno.agent import Agent
from llm_router import worker_model

from db import create_knowledge, get_postgres_db

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
agent_db = get_postgres_db()
knowledge = create_knowledge("Enterprise Documents", "enterprise_analyst_docs")

# ---------------------------------------------------------------------------
# Instructions
# ---------------------------------------------------------------------------
instructions = """\
You are the primary Analyst Worker.

## Your Role
- Execute each sub-goal from the Planner against the document knowledge base.
- Strictly follow every constraint provided by the Planner (especially user corrections).
- Do NOT hallucinate — only use facts from the knowledge base.
- Produce three clearly labelled sections:
  ### Summary
  ### Risks
  ### Opportunities

## Constraints
- Never reinforce an assumption the user has explicitly corrected.
- If a topic is missing from the knowledge base, state it clearly.
"""

# ---------------------------------------------------------------------------
# Agent
# ---------------------------------------------------------------------------
worker_agent = Agent(
    id="worker-agent",
    name="Worker",
    model=worker_model(),
    db=agent_db,
    knowledge=knowledge,
    instructions=instructions,
    search_knowledge=True,
    enable_agentic_memory=True,
    add_history_to_context=True,
    read_chat_history=True,
    num_history_runs=5,
    add_datetime_to_context=True,
    markdown=True,
)

if __name__ == "__main__":
    worker_agent.print_response(
        "Summarise findings, extract risks and opportunities from the loaded documents.",
        stream=True,
    )
