from typing import Dict


def apply_governance_rules(application: Dict) -> Dict:
    """Simple governance rules stub.

    Returns a dict with at least `decision` and `reason`.
    - If required documents are missing -> INCOMPLETE
    - If arrears_amount is 0 -> REFERRED (invalid)
    - Otherwise -> APPROVED
    """
    required_docs = [
        application.get("national_id"),
        application.get("income_proof"),
        application.get("reason_letter"),
        application.get("bank_statement"),
    ]

    if not all(required_docs):
        return {"decision": "INCOMPLETE", "reason": "Missing required documents"}

    try:
        arrears = float(application.get("arrears_amount", 0) or 0)
    except Exception:
        arrears = 0

    if arrears <= 0:
        return {"decision": "REFERRED", "reason": "Invalid arrears amount"}

    # default pass-through decision (simple stub)
    return {"decision": "APPROVED", "reason": "Passes governance checks"}
