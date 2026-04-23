def check_structure(normalized):
    method = normalized.get("method")
    url = normalized.get("url")
    headers = normalized.get("headers", {})
    query = normalized.get("query", {})
    body = normalized.get("body")

    # Method check
    if method not in ["GET", "POST", "DELETE"]:
        return {"pass": False, "reason": "Invalid method"}

    # URL check
    if not url or not url.startswith("http"):
        return {"pass": False, "reason": "Invalid URL"}

    # Endpoint shape
    if "/" not in url:
        return {"pass": False, "reason": "Malformed endpoint"}

    # Headers must be dict
    if not isinstance(headers, dict):
        return {"pass": False, "reason": "Invalid headers structure"}

    # Query must be dict
    if not isinstance(query, dict):
        return {"pass": False, "reason": "Invalid query structure"}

    # Body rules
    if method == "POST":
        if body is None:
            return {"pass": False, "reason": "POST request missing body"}

    return {"pass": True}