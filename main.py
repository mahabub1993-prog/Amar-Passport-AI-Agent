"""Run Amar Passport AI Agent from the VS Code terminal."""

import argparse
import json

from dotenv import load_dotenv

from src.amar_passport.applicant import prepare_applicant
from src.amar_passport.fallback import get_passport_data
from src.amar_passport.processing import generate_bilingual_report, safe_applicant_processing
from src.amar_passport.tests import run_tests


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Amar Passport AI Agent")
    parser.add_argument(
        "--run-agents", action="store_true",
        help="Execute the three CrewAI agents using the configured Groq API key.",
    )
    parser.add_argument(
        "--tests-only", action="store_true",
        help="Run assignment tests and exit.",
    )
    args = parser.parse_args()

    print("=" * 68)
    print("AMAR PASSPORT AI AGENT | MODULE 23")
    print("=" * 68)

    if args.tests_only:
        run_tests()
        return

    applicant = prepare_applicant()
    print("\\nAPPLICANT PROFILE")
    print(json.dumps(applicant, indent=2, ensure_ascii=False))

    print("\\nDETERMINISTIC SAFETY RESULT")
    print(json.dumps(safe_applicant_processing(applicant), indent=2, ensure_ascii=False))

    reports = generate_bilingual_report(applicant)
    print("\\n" + reports["english"])
    print("\\n" + reports["bangla"])

    data, source = get_passport_data()
    print(f"\\nKnowledge-base source: {source}")

    print("\\nRUNNING ASSIGNMENT TESTS")
    run_tests()

    if args.run_agents:
        from src.amar_passport.crew_agents import build_crew

        print("\\nSTARTING THREE-AGENT CREWAI WORKFLOW")
        crew, tasks = build_crew(applicant)
        crew.kickoff()
        print("\\nCREWAI TASK OUTPUTS")
        for index, task in enumerate(tasks, start=1):
            if task.output:
                print(f"\\n--- TASK {index} ---")
                print(task.output.raw)
    else:
        print(
            "\\nCrewAI LLM execution was not started. "
            "To run all three live agents, use: python main.py --run-agents"
        )


if __name__ == "__main__":
    main()
