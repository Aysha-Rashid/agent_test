from crewai import Agent
from agents.llm_config import get_llm

def create_decision_agent():
    return Agent(
        role="Rescheduling Decision Officer",
        goal="Make the final rescheduling decision including approved amount and duration based on rules and assessments",
        backstory="""You are the final decision-maker for housing rescheduling requests. 
        You take inputs from document verification, financial assessment, and risk classification 
        to produce a fair, consistent, and well-documented rescheduling decision.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm(),
    )