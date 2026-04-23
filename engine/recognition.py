# request_normalizer.py
from urllib.parse import urlparse, parse_qs


def normalize_request(method, url, headers=None, body=None):
    parsed = urlparse(url)

    query = {}
    parsed_qs = parse_qs(parsed.query)

    for key, value in parsed_qs.items():
        if len(value) == 1:
            query[key] = value[0]
        else:
            query[key] = value

    content_type = ""
    if headers:
        content_type = headers.get("content-type", "") or headers.get("Content-Type", "")

    if content_type:
        content_type = content_type.split(";")[0].strip().lower()

    return {
        "method": method,
        "url": url,  # FIX: keep full original URL
        "path": parsed.path or "/",
        "query": query,
        "headers": headers if headers else {},
        "body": body,
        "content_type": content_type
    }