def check_injection(normalized):
    query = normalized.get("query", {})
    body = normalized.get("body")

    patterns = ["'", "--", ";", "/*", "*/", " OR ", " AND ", "<script>"]

    # check query
    for k, v in query.items():
        if isinstance(v, str):
            for p in patterns:
                if p.lower() in v.lower():
                    return {
                        "pass": False,
                        "reason": f"Injection pattern in query param '{k}'"
                    }

    # check body
    if isinstance(body, str):
        for p in patterns:
            if p.lower() in body.lower():
                return {
                    "pass": False,
                    "reason": "Injection pattern in body"
                }

    return {"pass": True}