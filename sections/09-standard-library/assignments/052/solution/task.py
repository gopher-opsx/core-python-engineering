import json


def solve(text, env):
    options = json.loads(text)
    value = env.get("FORMAT", options.get("format", "csv"))
    if not isinstance(value, str) or value.strip().lower() not in ("json", "csv"):
        raise ValueError("format")
    return value.strip().lower()
