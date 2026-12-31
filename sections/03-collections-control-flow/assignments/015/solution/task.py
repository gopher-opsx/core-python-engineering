def solve(base: dict[str, str], choices: dict[str, str]) -> tuple[dict[str, str], str]:
    merged = {**base, **choices}
    return merged, merged.get("seat", "any")
