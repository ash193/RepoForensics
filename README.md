# RepoForensics

RepoForensics is an evidence-driven AI application designed to investigate software defects within unfamiliar codebases. The project aims to leverage agentic AI, repository exploration, hypothesis generation, and evidence validation to identify potential root causes and produce structured investigation reports.

## Project Status

Currently in early development. The initial implementation establishes direct LLM communication and provides preliminary bug report analysis.

## Current Features

- Command-line bug report submission
- Direct OpenAI Responses API integration
- Preliminary root cause hypothesis generation
- Identification of additional evidence needed for investigation
- Environment-based model configuration

## Technology Stack

- Python
- OpenAI Responses API
- GPT-5.4 mini
- python-dotenv

## Getting Started

### Installation

```bash
git clone <repository-url>
cd RepoForensics

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

### Environment Configuration

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-5.4-mini
```

### Usage

```bash
python main.py
```

Enter a software defect description when prompted.

## Development Roadmap

- [ ] Foundational agent implementation
- [ ] Structured model outputs
- [ ] Function calling and tool execution
- [ ] Bounded agent execution loop
- [ ] Secure repository exploration
- [ ] Evidence-driven defect investigation
- [ ] Security and reliability safeguards
- [ ] Automated testing and agent evaluations
- [ ] Backend API and database persistence
- [ ] User interface and deployment

## Project Objectives

- Develop an AI agent without initially relying on an agent framework.
- Produce evidence-backed investigations rather than unsupported conclusions.
- Implement secure and controlled repository exploration.
- Evaluate investigation accuracy, reliability, and token efficiency.
- Apply software engineering best practices throughout development.
