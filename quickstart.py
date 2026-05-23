from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is not set")

# client = genai.Client(api_key=api_key)

client = genai.Client(api_key=api_key)

applicant_data = """
Applicant ID: 001
Arrears Amount: 15,000 AED
Monthly Income: 8,000 AED
Monthly Obligations: 3,000 AED
Delay Duration: 4 months
Reason: Job loss
Documents Submitted: Yes
"""

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=f"Evaluate this rescheduling request and give a decision:\n{applicant_data}",
)

print(response.text)