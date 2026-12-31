def solve(hour: int, paid: bool, account: bool) -> bool:
    return 8 <= hour < 18 and (paid or account)
