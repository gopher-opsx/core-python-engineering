from collections.abc import Callable


def solve(names: list[str], score: Callable[[str], int]) -> list[str]:
    return sorted(names, key=score)
