def solve(required: list[str], installed: list[str]) -> list[str]:
    return sorted(set(required) - set(installed))
