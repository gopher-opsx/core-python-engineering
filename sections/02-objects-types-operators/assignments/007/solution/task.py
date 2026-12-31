def solve(count: int, size: int) -> tuple[int, int]:
    full = count // size
    spare = count % size
    return full, spare
