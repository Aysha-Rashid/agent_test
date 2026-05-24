from crewai import Agent
from agents.llm_config import get_llm

# agents/escalation_agent.py
def create_escalation_agent():
    return Agent(
        role="Escalation and Referral Officer",
        goal="Identify cases that require human review and prepare a detailed escalation report",
        backstory="""You handle exceptional cases that cannot be automatically processed. 
        You prepare clear, detailed reports for human officers explaining exactly why 
        a case needs manual review and what specific concerns need to be addressed.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm(),
    )
