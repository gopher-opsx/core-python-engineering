from collections.abc import Callable


# Supplied rejection helper. Decide when to call it.
def reject() -> None:
    raise ValueError("Invalid input")


def line_cost(price: int, quantity: int) -> int:
    # TODO Validate and price a single line.
    raise NotImplementedError


def solve(lines: list[tuple[int, int]], *, discount: Callable[[int], int]) -> int:
    # TODO Compute the net total with the injected policy.
    raise NotImplementedError


if __name__ == "__main__":
    print(solve([(350, 2), (100, 1)], discount=lambda amount: amount // 10))
