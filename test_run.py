from engine.core import run_engine

test_input = {
    "method": "GET",
    "url": "http://example.com/users/123",
    "headers": {
        "Authorization": "Bearer token_user_123"
    },
    "query": {},
    "body": None
}

result = run_engine(test_input)
print(result)