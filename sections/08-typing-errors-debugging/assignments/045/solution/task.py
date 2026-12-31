type Rates = dict[str, int]


def solve(rates: Rates, code: str) -> int | None:
    return rates.get(code.strip().upper())
