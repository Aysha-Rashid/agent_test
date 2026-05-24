import streamlit as st
import sys
sys.path.append("..")
from main import process_application

st.title("🏠 Housing Arrears Rescheduling Agent")
st.subheader("Submit a rescheduling request")

with st.form("application_form"):
    applicant_id = st.text_input("Applicant ID")
    arrears = st.number_input("Total Arrears Amount (AED)", min_value=0)
    income = st.number_input("Monthly Income (AED)", min_value=0)
    obligations = st.number_input("Monthly Financial Obligations (AED)", min_value=0)
    delay = st.number_input("Delay Duration (months)", min_value=0)
    reason = st.selectbox("Reason for Request", ["Job loss", "Medical emergency", "Salary reduction", "Other"])
    
    st.markdown("**Required Documents**")
    national_id = st.checkbox("National ID")
    income_proof = st.checkbox("Income Proof")
    reason_letter = st.checkbox("Reason Letter")
    bank_statement = st.checkbox("Bank Statement")

    submitted = st.form_submit_button("Submit Application")

if submitted:
    docs_complete = all([national_id, income_proof, reason_letter, bank_statement])
    
    application = {
        "applicant_id": applicant_id,
        "arrears_amount": arrears,
        "monthly_income": income,
        "monthly_obligations": obligations,
        "delay_duration_months": delay,
        "reason": reason,
        "documents_complete": docs_complete,
        "national_id": national_id,
        "income_proof": income_proof,
        "reason_letter": reason_letter,
        "bank_statement": bank_statement
    }

    with st.spinner("Agents are evaluating your application..."):
        result = process_application(application)

    st.success("Assessment Complete")
    st.json(result)