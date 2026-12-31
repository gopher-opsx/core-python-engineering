def pay(hours: int, rate: int) -> int:
    if hours < 0:
        raise ValueError("Negative hours")
    return hours * rate
