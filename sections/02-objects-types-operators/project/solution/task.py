def solve(account: str, raw: str, allowance: int, rate: int) -> str:
    hours = int(raw)
    over = hours > allowance
    cents = (hours - allowance) * over * rate
    return f"{account.upper()} {cents} cents over={over}"


if __name__ == "__main__":
    print(solve("studio", "13", 10, 25))
