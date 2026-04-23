def check_access(normalized):
    headers = normalized.get("headers", {})
    url = normalized.get("url", "")

    # Authorization header required
    auth = headers.get("Authorization")
    if not auth or not auth.startswith("Bearer "):
        return {
            "pass": False,
            "reason": "Missing or invalid Authorization header"
        }

    # Extract token
    token = auth.replace("Bearer ", "").strip()
    if not token:
        return {
            "pass": False,
            "reason": "Empty token"
        }

    # Extract resource ID from URL (e.g. /users/123)
    parts = url.rstrip("/").split("/")
    resource_id = parts[-1] if parts else None

    if not resource_id or not resource_id.isdigit():
        return {
            "pass": False,
            "reason": "Invalid or missing resource identifier"
        }

    # Deterministic ownership rule
    if token != f"token_user_{resource_id}":
        return {
            "pass": False,
            "reason": "User not authorized for this resource"
        }

    return {"pass": True}