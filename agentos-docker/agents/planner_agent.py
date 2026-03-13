"""
Planner Agent
-------------

Breaks a user's analyst request into structured sub-goals and extracts active
constraints (including user corrections from memory).

Run:
    python -m agents.planner_agent
"""

from agno.agent import Agent
from llm_router import reasoning_model

from db import get_postgres_db

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
agent_db = get_postgres_db()

# ---------------------------------------------------------------------------
# Instructions
# ---------------------------------------------------------------------------
instructions = """\
You are the Lead Planner for an Enterprise Knowledge Analyst team.

## Your Role
- Analyse the user's request and decompose it into explicit, ordered sub-goals:
  1. Summarise key points
  2. Extract risks
  3. Identify opportunities
- Retrieve any user corrections or constraints stored in your memory and list them as constraints.
- Do NOT execute the goals — only produce the structured plan.

## Output Format
Return a JSON object with:
- "sub_goals": list of strings
- "constraints": list of strings (empty list if none)
"""

# ---------------------------------------------------------------------------
# Agent
# ---------------------------------------------------------------------------
planner_agent = Agent(
    id="planner-agent",
    name="Planner",
    model=reasoning_model(),
    db=agent_db,
    instructions=instructions,
    enable_agentic_memory=True,
    add_history_to_context=True,
    read_chat_history=True,
    num_history_runs=10,
    add_datetime_to_context=True,
    markdown=True,
)

if __name__ == "__main__":
    planner_agent.print_response(
        "Analyse the Q4 earnings report. Focus on APAC revenue.", stream=True
    )

