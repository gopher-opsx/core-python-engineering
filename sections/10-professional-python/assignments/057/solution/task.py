def solve(names: list[str | None]) -> list[str]:
    """Keep nonblank display names in order."""
    return [name.strip() for name in names if name is not None and name.strip()]
