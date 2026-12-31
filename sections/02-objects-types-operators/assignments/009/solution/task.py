def solve(score: int | None) -> tuple[bool, bool]:
    submitted = score is not None
    positive = bool(score)
    return submitted, positive
