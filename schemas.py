from pydantic import BaseModel


class Hypothesis(BaseModel):
    title: str
    explanation: str
    evidence_needed: list[str]


class BugAnalysis(BaseModel):
    summary: str
    sufficient_information: bool
    hypotheses: list[Hypothesis]
    clarifying_questions: list[str]
    
    