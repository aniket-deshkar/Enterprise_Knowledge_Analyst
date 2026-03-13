"""
Critic Agent
------------

Validates the Worker's output against the Planner's goals and constraints.
Prevents memory drift by flagging outputs that contradict prior user corrections.

Run:
    python -m agents.critic_agent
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
You are the Senior Quality Assurance Critic.

## Your Role
- Validate the Worker's analysis against:
  1. The Planner's sub-goals — were all addressed?
  2. The Planner's constraints — especially user corrections.
  3. Factual accuracy — no unsupported claims.

## Output Format
Return a structured report:
- **Verdict**: PASS or FAIL
- **Coverage**: Which sub-goals were addressed / missed
- **Constraint Compliance**: Were all constraints followed?
- **Corrections** (if FAIL): Specific, actionable corrections
- **Final Output**: The corrected or validated analyst report

If the output passes, copy the Worker's output verbatim as the Final Output.
"""

# ---------------------------------------------------------------------------
# Agent
# ---------------------------------------------------------------------------
critic_agent = Agent(
    id="critic-agent",
    name="Critic",
    model=reasoning_model(),
    db=agent_db,
    instructions=instructions,
    enable_agentic_memory=True,
    add_history_to_context=True,
    read_chat_history=True,
    num_history_runs=5,
    add_datetime_to_context=True,
    markdown=True,
)

if __name__ == "__main__":
    critic_agent.print_response(
        "Evaluate the following Worker output: [paste worker output here]", stream=True
    )
