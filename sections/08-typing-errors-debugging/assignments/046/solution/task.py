from typing import Protocol


class Priced(Protocol):
    def cost(self) -> int: ...


def solve[T: Priced](a: T, b: T) -> T:
    return a if a.cost() <= b.cost() else b
