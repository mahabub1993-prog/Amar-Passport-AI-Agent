# 🇧🇩 Amar Passport AI Agent

### An AI-Powered Multi-Agent Virtual Consular Assistant for Bangladesh e-Passport Applicants

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![CrewAI](https://img.shields.io/badge/Framework-CrewAI-orange)
![Groq](https://img.shields.io/badge/LLM-Groq-green)
![Status](https://img.shields.io/badge/Status-Working%20Prototype-success)
![Module](https://img.shields.io/badge/Assignment-Module%2023-blueviolet)

**Amar Passport AI Agent** is an educational multi-agent AI application developed as part of Module 23 – Applied AI with Multi-Agent Systems (CrewAI).

The project demonstrates a Virtual Consular Officer workflow designed to assist Bangladesh e-Passport applicants with eligibility assessment, passport fee calculation, and document checklist preparation.

Using CrewAI and a Groq-powered language model, three specialized AI agents collaborate through sequential task execution to generate structured passport readiness information in both English and Bangla.

---

## 🎯 Project Objectives

- Evaluate applicant eligibility using configured passport policies.
- Validate requested passport validity.
- Calculate passport fees using a local fee database.
- Generate applicant-specific document checklists.
- Coordinate multiple specialized AI agents.
- Implement sequential task execution and context sharing.
- Generate bilingual passport readiness reports.
- Handle invalid inputs and policy violations.
- Demonstrate local database fallback when external data retrieval is unavailable.

---

## ✨ Key Features

- Three specialized CrewAI agents.
- Sequential multi-agent workflow.
- Policy-based eligibility validation.
- Deterministic passport fee calculation.
- Local fee database for 48-page and 64-page passports.
- VAT-inclusive fee handling (15% VAT).
- Customized document checklist.
- Applicant input validation and error handling.
- English and Bangla report generation.
- Minor applicant safety validation.
- Local database fallback mechanism.
- Automated assignment test suite.

---

## 🤖 Multi-Agent Architecture

The system uses three specialized AI agents.

### 1. Bangladesh E-Passport Policy Guardian

**Role:** Policy and Eligibility Specialist

Responsibilities:

- Analyze applicant age and category.
- Check requested passport validity.
- Validate eligibility against the configured policy database.
- Identify invalid passport validity requests.
- Provide policy assessment to subsequent tasks.

### 2. Chancellor of the Exchequer – Passport Fee Auditor

**Role:** Passport Fee Calculation Specialist

Responsibilities:

- Analyze passport page count.
- Check requested validity and delivery type.
- Retrieve applicable fees from the local database.
- Verify fee approval based on policy results.
- Prevent duplicate VAT calculations.

### 3. Bangladesh E-Passport Document Checklist Specialist

**Role:** Document Checklist Specialist

Responsibilities:

- Analyze applicant category and profile.
- Prepare the relevant document checklist.
- Use the configured document database.
- Consider applicable profession and name-change information.
- Avoid introducing unsupported document requirements.

---

## 🔄 Multi-Agent Workflow

The project uses CrewAI sequential task execution.

```mermaid
flowchart TD
    A[Applicant Profile] --> B[Policy Guardian]
    B --> C[Fee Auditor]
    C --> D[Document Checklist Specialist]
    D --> E[Passport Readiness Report]
    E --> F[English and Bangla Output]

    B -. Policy Context .-> D
    B -. Policy Context .-> C

    style A fill:#dbeafe,stroke:#2563eb,color:#111
    style B fill:#dcfce7,stroke:#16a34a,color:#111
    style C fill:#fef3c7,stroke:#d97706,color:#111
    style D fill:#f3e8ff,stroke:#9333ea,color:#111
    style E fill:#dbeafe,stroke:#2563eb,color:#111
    style F fill:#dcfce7,stroke:#16a34a,color:#111
```

### Workflow Explanation

1. The applicant provides their profile and passport preferences.
2. The Policy Guardian evaluates eligibility and requested validity.
3. The Fee Auditor calculates the applicable passport fee using policy context.
4. The Document Architect prepares the document checklist using applicant information and policy context.
5. The system generates structured passport readiness information.

**Important:** The Policy Guardian output is explicitly passed as context to the Fee Auditor and Document Architect tasks. The tasks execute sequentially.

---

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| CrewAI | Multi-agent orchestration |
| Groq | LLM inference provider |
| GPT-OSS 120B | Configured language model |
| python-dotenv | Environment variable management |
| Local Python databases | Policy, fee and document information |
| VS Code | Development environment |
| Git and GitHub | Version control and project hosting |

---

## 📁 Project Structure

```text
Amar_passport_AI_Agent/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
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
│
└── tests/
    └── README.md
```

---

## 🚀 Installation and Setup

### Requirements

- Python 3.12 (recommended and locally tested).
- Git.
- Groq API key for live CrewAI execution.
- VS Code with the Python extension (recommended).

### Step 1: Clone the Repository

```bash
git clone https://github.com/mahabub1993-prog/Amar-Passport-AI-Agent.git

cd Amar-Passport-AI-Agent
```

### Step 2: Create a Virtual Environment

```powershell
py -3.12 -m venv .venv
```

### Step 3: Activate the Environment

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```powershell
python -m pip install --upgrade pip

pip install -r requirements.txt
```

---

## 🔑 Groq API Configuration

The project uses Groq for live LLM-powered CrewAI execution.

### Step 1: Create the Environment File

Copy `.env.example` and create a local `.env` file:

```powershell
Copy-Item .env.example .env
```

### Step 2: Configure Environment Variables

Open `.env` and configure your own Groq API key:

```env
GROQ_API_KEY_MODULE23=your_groq_api_key_here
GROQ_MODEL=groq/openai/gpt-oss-120b
```

Replace the placeholder with your own valid API key.

**Security Notice:**

- Never upload `.env` to GitHub.
- Never expose API keys in Python files, README files, screenshots, or public repositories.
- The `.gitignore` file excludes `.env` and virtual environment directories.
- Commit `.env.example` with placeholder values only.

---

## ▶️ Running the Project

### 1. Run the Deterministic Application

```powershell
python main.py
```

This runs the application's deterministic processing, readiness reporting, and assignment checks according to the implemented application flow.

### 2. Run Assignment Tests Only

```powershell
python main.py --tests-only
```

### 3. Run the Three Live CrewAI Agents

```powershell
python main.py --run-agents
```

This starts the sequential CrewAI workflow using the configured Groq model.

**Note:** Live CrewAI execution makes external API calls and is subject to your Groq account's usage limits.

---

## 🧪 Testing and Validation

The project includes automated tests covering the main assignment requirements.

### Test Coverage

- Policy eligibility validation.
- Passport fee calculation.
- Document checklist generation.
- Invalid minor applicant safety validation.
- Input validation and error handling.
- Local database fallback.
- English and Bangla report generation.

### Latest Local Test Results

```text
PASS | Policy tests
PASS | Fee tests
PASS | Document checklist tests
PASS | Invalid minor safety test
PASS | Input validation and error handling
PASS | Local database fallback test
PASS | English and Bangla report tests

ALL ASSIGNMENT TESTS PASSED.
```

The live three-agent CrewAI workflow was also executed successfully in the local development environment.

---

## 🌐 Bilingual Support

The application supports two output languages:

- English
- Bangla (বাংলা)

This bilingual reporting approach aims to make passport readiness information more accessible to Bangladeshi applicants.

---

## 🗂️ Policy and Fee Database

The project uses locally configured policy, fee, and document information.

### Passport Fee Reference

The following are the configured local fee values:

| Pages | Validity | Regular | Express | Super Express |
|---|---:|---:|---:|---:|
| 48 | 5 years | 4,025 | 6,325 | 8,625 |
| 48 | 10 years | 5,750 | 8,050 | 10,350 |
| 64 | 5 years | 6,325 | 8,625 | 12,075 |
| 64 | 10 years | 8,050 | 10,350 | 13,800 |

All amounts are in BDT.

**VAT Note:** The configured fee database treats these amounts as inclusive of 15% VAT. The system does not add VAT a second time.

### Policy Configuration

- Applicants under 18: 5-year validity only.
- Applicants aged 18 and above: 5-year or 10-year validity.
- Applicants over 65: 5-year or 10-year validity under the configured policy.

These rules reflect the assignment's configured policy data, not a guarantee of current government policy.

---

## 🔄 Local Database Fallback

The fallback module demonstrates how the application can select configured local data when external data retrieval is unavailable.

The original assignment documented an HTTP 403 response from the official Bangladesh e-Passport website.

Therefore:

- The project uses local fallback data.
- It does not claim successful live government website scraping.
- Policy and fee information should be independently verified before real-world use.

---

## 🔮 Future Improvements

Potential future development directions include:

- Modern web-based user interface.
- Interactive applicant profile form.
- PDF passport readiness report generation.
- Improved document verification.
- Official policy and fee data integration.
- Enhanced Bangla language responses.
- Expanded automated test coverage.
- Improved AI agent evaluation and output consistency.
- Workflow visualization and execution monitoring.

These are proposed enhancements and are not claimed as currently implemented features.

---

## 🛡️ Important Limitations

- This project is an educational multi-agent AI prototype.
- Policy, fee, and document information depends on the configured local databases.
- External government data retrieval is not currently implemented as a successful live scraping integration.
- AI-generated explanations may require human verification.
- The application does not replace official passport authority decisions.

Applicants should always verify current requirements, fees, and procedures through the official Bangladesh e-Passport portal before applying.

---

## 👨‍💻 Project Information

| Field | Information |
|---|---|
| Project Name | Amar Passport AI Agent |
| Assignment | Module 23 |
| Course Topic | Applied AI with Multi-Agent Systems |
| Framework | CrewAI |
| LLM Provider | Groq |
| Configured Model | GPT-OSS 120B |
| Primary Language | Python |
| Developer | Mahabub |

### GitHub Repository

[Amar Passport AI Agent – GitHub](https://github.com/mahabub1993-prog/Amar-Passport-AI-Agent)

---

## 📜 Disclaimer

This project is developed for educational and demonstration purposes.

It is not an official Bangladesh Government application, does not provide legally binding passport eligibility decisions, and is not affiliated with the Bangladesh Department of Immigration and Passports.

Always verify passport policies, fees, and document requirements through official government sources.

---

**Built with Python, CrewAI, and Groq AI.**

🇧🇩 Made for the Bangladesh e-Passport assistance workflow.