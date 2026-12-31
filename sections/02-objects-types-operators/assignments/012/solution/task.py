def solve(payload: bytes, previous: int) -> int:
    return previous + int(payload.decode("utf-8"))
