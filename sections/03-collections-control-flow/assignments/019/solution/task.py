def solve(sales: list[tuple[str, int]], minimum: int) -> list[str]:
    return [name.upper() for name, amount in sales if amount >= minimum]
