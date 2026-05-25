import json
from pathlib import Path
from typing import Dict, List

CASES_FILE = Path(__file__).resolve().parent / "cases.json"


def init_db() -> None:
    """Ensure the cases file exists."""
    if not CASES_FILE.exists():
        CASES_FILE.write_text("[]")


def _read_cases() -> List[Dict]:
    try:
        return json.loads(CASES_FILE.read_text())
    except Exception:
        return []


def _write_cases(cases: List[Dict]) -> None:
    CASES_FILE.write_text(json.dumps(cases, indent=2))


def save_case(application: Dict, rules_result: Dict, result_str: str) -> None:
    cases = _read_cases()
    entry = {
        "application": application,
        "rules_result": rules_result,
        "result": result_str,
    }
    cases.append(entry)
    _write_cases(cases)


def find_similar_cases(application: Dict) -> List[Dict]:
    """A simple similarity heuristic: returns cases with arrears within +/-10%.
    If none found return empty list.
    """
    try:
        arrears = float(application.get("arrears_amount", 0) or 0)
    except Exception:
        arrears = 0

    if arrears <= 0:
        return []

    cases = _read_cases()
    similar = []
    for c in cases:
        a = c.get("application", {}).get("arrears_amount")
        try:
            a = float(a)
        except Exception:
            continue
        if abs(a - arrears) <= 0.1 * arrears:
            similar.append(c)
    return similar
