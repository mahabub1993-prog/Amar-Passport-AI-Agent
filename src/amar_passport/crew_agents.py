"""CrewAI agent, task, and sequential crew construction."""

import json
import os

from .database import PASSPORT_DB
from .documents import get_required_documents
from .fees import calculate_passport_fee
from .policy import evaluate_policy


def build_crew(applicant):
    """Build the three-agent CrewAI workflow. Requires GROQ_API_KEY_MODULE23."""
    api_key = os.getenv("GROQ_API_KEY_MODULE23")
    if not api_key:
        raise RuntimeError(
            "Missing GROQ_API_KEY_MODULE23. Copy .env.example to .env and add your key."
        )

    # Imported lazily so the deterministic application and tests can run
    # without installing CrewAI or configuring an LLM.
    from crewai import Agent, Task, Crew, Process, LLM

    model_name = os.getenv("GROQ_MODEL", "groq/openai/gpt-oss-120b")
    llm = LLM(model=model_name, api_key=api_key, temperature=0.1)

    policy_guardian = Agent(
        role="Bangladesh E-Passport Policy Guardian",
        goal=(
            "Evaluate applicant eligibility using only the supplied policy database, "
            "identify permitted passport validity, and flag invalid requests."
        ),
        backstory=(
            "You are a careful Bangladesh E-Passport policy specialist. "
            "You never invent rules. You distinguish minors from adults and "
            "report uncertainty when the supplied database does not answer a question."
        ),
        llm=llm, verbose=True, allow_delegation=False,
    )
    fee_calculator = Agent(
        role="Chancellor of the Exchequer - Passport Fee Auditor",
        goal=(
            "Audit the fee calculation using the supplied 2026 local fee database, "
            "page count, approved validity, and delivery category."
        ),
        backstory=(
            "You are a precise financial auditor. You use the exact database amount, "
            "clearly state that the stored fees include 15% VAT, and never add VAT twice."
        ),
        llm=llm, verbose=True, allow_delegation=False,
    )
    document_architect = Agent(
        role="Bangladesh E-Passport Document Checklist Specialist",
        goal=(
            "Prepare a clear, customized document checklist based on applicant age, "
            "profession, and name-change information."
        ),
        backstory=(
            "You are an experienced documentation officer. You check minor documents, "
            "government GO/NOC, private-sector profession proof, and name-change evidence."
        ),
        llm=llm, verbose=True, allow_delegation=False,
    )

    policy_preview = evaluate_policy(applicant)
    fee_preview = calculate_passport_fee(
        applicant["pages"], applicant["requested_validity"],
        {"normal": "regular", "urgent": "express", "very_urgent": "super_express"}[
            applicant["urgency"]
        ],
    )
    docs_preview = get_required_documents(
        applicant["age"], applicant["profession"], applicant["name_changed"]
    )

    policy_task = Task(
        description=f"""
Review this Bangladesh E-Passport applicant using only the policy rules supplied below.
Applicant profile:
{json.dumps(applicant, indent=2)}
Configured policy:
{json.dumps(PASSPORT_DB["policy"], indent=2)}
Deterministic policy evaluation:
{json.dumps(policy_preview, indent=2)}
Explain applicant category, requested validity, allowed validity options,
identification requirement, and final eligibility. Do not invent policy rules.
""",
        expected_output=(
            "A concise policy decision with applicant category, allowed validity, "
            "identification requirement, VALID/INVALID status, and reason."
        ),
        agent=policy_guardian,
    )
    fee_task = Task(
        description=f"""
Act as the passport fee auditor.
Applicant fee inputs:
Pages: {applicant["pages"]}
Requested validity: {applicant["requested_validity"]} years
Urgency: {applicant["urgency"]}
Deterministic fee lookup:
{json.dumps(fee_preview, indent=2)}
Use the Policy Guardian's task output as context. If the applicant is INVALID,
state that the fee is not approved. If VALID, report the exact total_fee_bdt.
The database amount already includes 15% VAT; do not add VAT again.
""",
        expected_output="A fee audit with eligibility dependency, exact BDT fee, and VAT status.",
        agent=fee_calculator,
        context=[policy_task],
    )
    document_task = Task(
        description=f"""
Prepare the customized Bangladesh E-Passport document checklist.
Applicant profile:
{json.dumps(applicant, indent=2)}
Deterministic checklist:
{json.dumps(docs_preview, indent=2)}
Use the Policy Guardian's output as context. Do not add documents not listed above.
""",
        expected_output="A customized document checklist with age/profession/name-change conditions.",
        agent=document_architect,
        context=[policy_task],
    )

    crew = Crew(
        agents=[policy_guardian, fee_calculator, document_architect],
        tasks=[policy_task, fee_task, document_task],
        process=Process.sequential,
        verbose=True,
    )
    return crew, [policy_task, fee_task, document_task]
