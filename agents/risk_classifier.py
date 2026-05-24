from crewai import Agent
from agents.llm_config import get_llm

# agents/risk_classifier.py
def create_risk_classifier():
    return Agent(
        role="Risk Classification Officer",
        goal="Classify the risk level of each application as LOW, MEDIUM, or HIGH based on financial indicators",
        backstory="""You are a risk management expert at a UAE housing authority. 
        You identify patterns that indicate high-risk cases that need human review, 
        such as unusually high arrears, long delays, or suspicious financial patterns.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm(),
    )
