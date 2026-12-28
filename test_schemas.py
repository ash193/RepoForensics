from schemas import Hypothesis, BugAnalysis

hypothesis = Hypothesis(
    title="Missing ownership filter",
    explanation="The database query may not restrict results to the authenticated user.",
    evidence_needed=["Endpoint implementation", "Database query"]
)

bug = BugAnalysis(
    summary="Users can access other users jobs",
    sufficient_information=True,
    hypotheses=[hypothesis],
    clarifying_questions=["Does the issue affect both list and detail endpoints?"]
    
)

print(bug.model_dump())
print(bug.model_dump_json(indent=2))