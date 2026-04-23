from engine.structure import check_structure
from engine.injection import check_injection
from engine.access import check_access


def run_engine(normalized):
    # Step 1 — Recognition
    if not normalized or "method" not in normalized or "url" not in normalized:
        return fail("recognition", "Invalid API structure", "Input not recognizable")

    # Step 2 — Structure
    structure_result = check_structure(normalized)
    if not structure_result["pass"]:
        return fail("structure", structure_result["reason"], "Malformed request")

    # Step 3 — Injection
    injection_result = check_injection(normalized)
    if not injection_result["pass"]:
        return fail("injection", injection_result["reason"], "Injection risk")

    # Step 4 — Access
    access_result = check_access(normalized)
    if not access_result["pass"]:
        return fail("access", access_result["reason"], "Unauthorized access (IDOR risk)")

    # Step 5 — Pass
    return {
        "status": "pass",
        "message": "Valid and safe within constraints"
    }


def fail(stage, reason, impact):
    return {
        "status": "fail",
        "stage": stage,
        "reason": reason,
        "impact": impact
    }