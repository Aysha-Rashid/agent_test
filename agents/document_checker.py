# agents/document_checker.py
from crewai import Agent
from agents.llm_config import get_llm

def create_document_checker():
    return Agent(
        role="Document Verification Officer",
        goal="Verify that all required documents are present and valid in the rescheduling application",
        backstory="""You are a meticulous document verification officer at a UAE housing authority. 
        You check every application for completeness before it proceeds to financial assessment. 
        You never let incomplete applications through.""",
        verbose=True,
        allow_delegation=False,
        llm=get_llm(),
    )
