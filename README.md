# Amar Passport AI Agent

**Module 23 — Applied AI with Multi-Agent Systems (CrewAI)**

A multi-agent Virtual Consular Officer prototype for Bangladesh e-Passport applicants.

## Features

- Three specialized CrewAI agents: Policy Guardian, Fee Calculator, and Document Architect.
- Sequential task execution with policy output passed as context to the fee and document tasks.
- Applicant input validation and deterministic eligibility checks.
- 2026 local fee lookup for 48-page and 64-page passports.
- Fee database values treated as inclusive of 15% VAT; VAT is not added twice.
- Customized document checklist based on age, profession, and name-change status.
- English and Bangla readiness reports.
- Invalid minor / 10-year request test and error-handling tests.
- Local database fallback demonstration.

## Project structure

```text
amar_passport_ai_agent/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── src/
│   └── amar_passport/
│       ├── __init__.py
│       ├── applicant.py
│       ├── database.py
│       ├── policy.py
│       ├── fees.py
│       ├── documents.py
│       ├── processing.py
│       ├── fallback.py
│       ├── crew_agents.py
│       └── tests.py
└── tests/
    └── (reserved for additional pytest tests)
```

## 1. Requirements

- Python 3.10–3.13 recommended.
- A Groq API key is required only for live CrewAI/LLM execution.
- VS Code with the Python extension is recommended.

## 2. Setup in VS Code

Open this project folder in VS Code, then open the integrated terminal.

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\\Scripts\\Activate.ps1
```

## 3. Configure the Groq API key

1. Copy `.env.example` and rename the copy to `.env`.
2. Open `.env`.
3. Replace the placeholder with your own Groq API key.
4. Never commit `.env` to GitHub. `.gitignore` excludes it.

```env
GROQ_API_KEY_MODULE23=your_actual_key
GROQ_MODEL=groq/openai/gpt-oss-120b
```

## 4. Run the project

Run the deterministic application, bilingual reports, and assignment tests:

```powershell
python main.py
```

Run only the tests:

```powershell
python main.py --tests-only
```

Run the three live CrewAI agents using Groq:

```powershell
python main.py --run-agents
```

The live CrewAI option makes API calls and may incur provider usage according to your Groq account limits.

## 5. Customize the applicant

The example applicant is defined in `src/amar_passport/applicant.py` under `DEFAULT_APPLICANT`.
Change the example values there for another test profile. Supported urgency values:

- `normal` → `regular`
- `urgent` → `express`
- `very_urgent` → `super_express`

Supported passport page counts: 48 and 64. Supported validity: 5 and 10 years, subject to the configured policy.

## 6. Workflow

```mermaid
flowchart TD
    A[Applicant Profile] --> B[Input Validation]
    B --> C[Policy Guardian]
    C --> D[Fee Calculator]
    C --> E[Document Architect]
    D --> F[Safety Processing]
    E --> F
    F --> G[English and Bangla Report]
```

The CrewAI tasks run sequentially: Policy Guardian → Fee Calculator → Document Architect.
The Policy Guardian task output is explicitly included as context in the Fee Calculator and Document Architect tasks.

## 7. Assignment policy and data note

The policy and fee values are the values configured in the supplied assignment notebook. In particular, the configured policy allows both 5-year and 10-year validity for applicants over 65. The fee amounts are treated as VAT-inclusive because that is how the supplied project database is configured.

The fallback module demonstrates selection of the local database when external data is not provided. It does **not** implement live scraping of the Bangladesh e-Passport website. The original notebook documented an HTTP 403 access response, so this project uses the local fallback rather than claiming a successful live scrape.

This is an educational assignment prototype, not an official government service. Verify current requirements and fees with the Bangladesh passport authority before real-world use.

## 8. GitHub safety checklist

- Commit `.env.example`, not `.env`.
- Do not paste API keys into Python files, README, screenshots, or GitHub.
- Keep `.venv/`, `__pycache__/`, and generated logs out of Git.
- Review `git status` before every push.
