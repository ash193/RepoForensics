import os
from schemas import BugAnalysis

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def analyze_bug(bug_report: str) -> BugAnalysis:
    client = OpenAI()

    response = client.responses.parse(
        model=os.getenv("OPENAI_MODEL"),
        instructions=(
    "Act as a software defect investigator. "
    "Identify potential root causes and explain why each is plausible. "
    "Identify what additional evidence is needed. "
    "Never present an unverified hypothesis as a confirmed finding. "
    "Assess whether meaningful preliminary analysis is possible. "
    "Avoid redundant hypotheses and permit an empty list when appropriate. "
    "Ask targeted questions when information is missing."
),
        input=bug_report,
        max_output_tokens=1000,
        text_format=BugAnalysis
    )
    
    return response.output_parsed

def main():
    bug_report = input("Enter information about a defect to analyze: ").strip()
    report = analyze_bug(bug_report)
    print(report.model_dump_json(indent=2))


if __name__ == "__main__":
    main()