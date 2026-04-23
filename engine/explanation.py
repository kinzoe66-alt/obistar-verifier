def format_response(result):
    if result["status"] == "pass":
        return {
            "status": "pass",
            "message": result["message"]
        }

    return {
        "status": "fail",
        "stage": result["stage"],
        "reason": result["reason"],
        "impact": result["impact"]
    }