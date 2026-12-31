import tomllib


def solve(text, required):
    scripts = tomllib.loads(text).get("project", {}).get("scripts", {})
    bad = []
    for name in set(required):
        parts = scripts.get(name, "").split(":")
        if len(parts) != 2 or not all(s.strip() for s in parts):
            bad.append(name)
    return sorted(bad)
