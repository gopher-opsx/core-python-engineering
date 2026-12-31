from .domain import pay


def estimate(raw: str, rate: int) -> str:
    amount = pay(int(raw), rate)
    return f"Estimate: {amount} credits"
