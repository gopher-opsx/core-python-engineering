from typing import Protocol


class Priced(Protocol):
    def cost(self) -> int: ...


def solve(a, b):
    # TODO Choose a supplier.
    raise NotImplementedError
