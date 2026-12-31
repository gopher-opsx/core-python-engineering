def solve(raw: str, rate: int) -> str:
    from pricing import charge

    return f"Fare {charge(int(raw), rate)}"
