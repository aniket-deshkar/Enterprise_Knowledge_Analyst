from pydantic import BaseModel, Field
from typing import List

class DocumentSummary(BaseModel):
    summary: str = Field(description="A concise summary of the document's main points.")
    risks: List[str] = Field(description="A list of risks identified in the document.")
    opportunities: List[str] = Field(description="A list of opportunities identified in the document.")

class CriticismReport(BaseModel):
    is_valid: bool = Field(description="Whether the worker's output is valid according to the planner's instructions and constraints.")
    feedback: str = Field(description="Detailed feedback on the worker's output, including any hallucinations or missed constraints.")
    corrected_output: str = Field(default="", description="If invalid, provide the corrected output here. Otherwise leave empty.")

class PlannerOutput(BaseModel):
    sub_goals: List[str] = Field(description="The list of steps the worker needs to take to answer the user query.")
    constraints: List[str] = Field(description="Constraints the worker must follow, extracted from the prompt or memory.")
