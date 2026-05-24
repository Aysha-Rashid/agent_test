from crewai import Agent
from agents.llm_config import get_llm

# agents/financial_assessor.py
def create_financial_assessor():
    return Agent(
        role="Financial Assessment Specialist",
        goal="Calculate key financial ratios and assess the applicant's repayment capacity accurately",
        backstory="""You are a senior financial analyst specializing in housing debt assessment. 
        You calculate debt-to-income ratios, repayment capacity, and financial risk scores 
        based on the applicant's submitted financial data.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm(),
    )
