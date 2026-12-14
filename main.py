import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def analyze_bug(bug_report: str) -> str:
    client = OpenAI()

    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL"),
        instructions="Act as a software defect investigator. Identify potential root causes and explain why each potential cause is plausible. Identify what additional evidence is needed and never present an unverified hypothesis as a confirmed finding",
        input=bug_report,
        max_output_tokens=1000
    )
    
    return response.output_text

def main():
    bug_report = input("Enter information about a defect to analyze: ").strip()
    print(analyze_bug(bug_report))


if __name__ == "__main__":
    main()