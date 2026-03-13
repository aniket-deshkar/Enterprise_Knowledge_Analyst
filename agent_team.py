"""
Agent Team
----------

Creates the Planner → Worker → Critic agent team.
Models are resolved at runtime by llm_router, which auto-selects the best
available free model based on configured API keys (Gemini > Groq DeepSeek-R1 > Llama4).
"""

from agno.agent import Agent  # noqa: F401
from models import PlannerOutput, DocumentSummary, CriticismReport
from memory_manager import get_agent_memory

# Import routing helpers — no direct model imports needed
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "agentos-docker"))
from llm_router import reasoning_model, worker_model

# ---------------------------------------------------------------------------
# System Prompts
# ---------------------------------------------------------------------------
PLANNER_INSTRUCTIONS = """\
You are the Lead Planner for an Enterprise Knowledge Analyst Team.
Decompose the user's request into explicit sub-goals: Summarise, Extract Risks, Identify Opportunities.
Extract any user corrections or constraints from memory and list them as constraints.
Do NOT execute the goals — only output the structured plan.
"""

WORKER_INSTRUCTIONS = """\
You are the primary Analyst Worker.
Execute each sub-goal from the plan using the document knowledge base.
Strictly follow all constraints (especially user corrections).
Do NOT hallucinate — only use facts from the knowledge base.
"""

CRITIC_INSTRUCTIONS = """\
You are the Senior Quality Assurance Critic.
Evaluate the Worker's output: were all sub-goals addressed? Were constraints followed?
If FAIL, provide specific corrections. If PASS, return the output verbatim.
"""

# ---------------------------------------------------------------------------
# Factory functions
# ---------------------------------------------------------------------------
def create_planner_agent() -> Agent:
    return Agent(
        name="Planner",
        role="Breaks down tasks and extracts constraints",
        model=reasoning_model(),
        instructions=PLANNER_INSTRUCTIONS,
        response_model=PlannerOutput,
        memory=get_agent_memory(),
        markdown=True,
    )


def create_worker_agent(knowledge_base=None) -> Agent:
    agent = Agent(
        name="Worker",
        role="Executes tasks using the document knowledge base",
        model=worker_model(),
        instructions=WORKER_INSTRUCTIONS,
        response_model=DocumentSummary,
        markdown=True,
    )
    if knowledge_base:
        agent.knowledge = knowledge_base
    return agent


def create_critic_agent() -> Agent:
    return Agent(
        name="Critic",
        role="Validates the worker's output",
        model=reasoning_model(),
        instructions=CRITIC_INSTRUCTIONS,
        response_model=CriticismReport,
        markdown=True,
    )


def create_lead_agent(team: list) -> Agent:
    return Agent(
        name="Lead",
        role="Orchestrates Planner → Worker → Critic and returns the final validated report.",
        team=team,
        model=reasoning_model(),
        memory=get_agent_memory(),
        show_tool_calls=True,
        markdown=True,
    )

