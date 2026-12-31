def solve(capacity: int, used: int) -> int:
    if used >= capacity:
        return 0
    return capacity - used
