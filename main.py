# from google import genai
# from dotenv import load_dotenv
# import os

# load_dotenv()

# api_key = os.getenv("GEMINI_API_KEY")
# if not api_key:
#     raise ValueError("GEMINI_API_KEY is not set")

# client = genai.Client(api_key=api_key)

# applicant_data = """
# Applicant ID: 001
# Arrears Amount: 15,000 AED
# Monthly Income: 8,000 AED
# Monthly Obligations: 3,000 AED
# Delay Duration: 4 months
# Reason: Job loss
# Documents Submitted: Yes
# """

# response = client.models.generate_content(
#     model="gemini-3.5-flash",
#     contents=f"Evaluate this rescheduling request and give a decision:\n{applicant_data}",
# )

# print(response.text)

from crewai import Crew, Task
from tools.rules_engine import apply_governance_rules
from tools.case_memory import init_db, save_case, find_similar_cases
from agents.document_checker import create_document_checker
from agents.financial_assessor import create_financial_assessor
from agents.risk_classifier import create_risk_classifier
from agents.decision_agent import create_decision_agent
from agents.escalation_agent import create_escalation_agent
import json

init_db()

def process_application(application_data: dict):

    # Step 1 — apply hard governance rules first (instant, no AI needed)
    rules_result = apply_governance_rules(application_data)

    # Step 2 — find similar past cases for context
    similar_cases = find_similar_cases(application_data)
    similar_cases_text = json.dumps(similar_cases, indent=2) if similar_cases else "No similar cases found yet."

    # Step 3 — create agents
    doc_checker = create_document_checker()
    fin_assessor = create_financial_assessor()
    risk_classifier = create_risk_classifier()
    decision_maker = create_decision_agent()
    escalation_officer = create_escalation_agent()

    # Step 4 — define tasks
    task1 = Task(
        description=f"""
        Verify the following application documents are complete and valid.
        Application Data: {json.dumps(application_data)}
        Required documents: National ID, Income Proof, Reason Letter, Bank Statement.
        Report any missing or invalid documents clearly.
        """,
        agent=doc_checker,
        expected_output="Document verification report listing complete or missing documents"
    )

    task2 = Task(
        description=f"""
        Perform a full financial assessment of this application.
        Application Data: {json.dumps(application_data)}
        Calculate: debt-to-income ratio, repayment capacity, monthly surplus.
        Rules engine result: {json.dumps(rules_result)}
        """,
        agent=fin_assessor,
        expected_output="Financial assessment report with all calculated ratios and capacity analysis"
    )

    task3 = Task(
        description=f"""
        Classify the risk level of this application as LOW, MEDIUM, or HIGH.
        Use the financial assessment and these similar past cases as reference:
        {similar_cases_text}
        Explain your risk classification clearly.
        """,
        agent=risk_classifier,
        expected_output="Risk classification with level and detailed justification"
    )

    task4 = Task(
        description=f"""
        Make the final rescheduling decision based on all previous assessments.
        Governance rules result: {json.dumps(rules_result)}
        If approved: specify exact monthly payment amount and duration in months.
        If referred: explain clearly why human review is needed.
        Output must be valid JSON with fields: decision, monthly_payment, duration_months, rationale, risk_level, referred_to_human
        """,
        agent=decision_maker,
        expected_output="Final decision in JSON format with all required fields"
    )

    # Step 5 — run the crew
    crew = Crew(
        agents=[doc_checker, fin_assessor, risk_classifier, decision_maker],
        tasks=[task1, task2, task3, task4],
        verbose=True,
        max_rpm=10
    )

    result = crew.kickoff()

    # Step 6 — handle escalation separately if needed
    if rules_result["decision"] in ["REFERRED", "INCOMPLETE"]:
        escalation_task = Task(
            description=f"""
            Prepare a detailed escalation report for the human officer.
            Application: {json.dumps(application_data)}
            Reason for referral: {rules_result["reason"]}
            Include all risk factors and recommended next steps.
            """,
            agent=escalation_officer,
            expected_output="Detailed escalation report for human officer"
        )
        escalation_crew = Crew(
            agents=[escalation_officer],
            tasks=[escalation_task],
            verbose=True
        )
        escalation_result = escalation_crew.kickoff()
        print("\n🚨 ESCALATION REPORT:\n", escalation_result)

    # Step 7 — save case to memory
    save_case(application_data, rules_result, str(result))

    return result


# Test it
if __name__ == "__main__":
    test_application = {
        "applicant_id": "UAE-001",
        "arrears_amount": 15000,
        "monthly_income": 8000,
        "monthly_obligations": 3000,
        "delay_duration_months": 4,
        "reason": "Job loss",
        "documents_complete": True,
        "national_id": True,
        "income_proof": True,
        "reason_letter": True,
        "bank_statement": True
    }

    result = process_application(test_application)
    print("\n✅ FINAL DECISION:\n", result)