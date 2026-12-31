from collections.abc import Callable


def line_cost(price: int, quantity: int) -> int:
    if price < 0 or quantity <= 0:
        raise ValueError("Invalid line")
    return price * quantity


def solve(lines: list[tuple[int, int]], *, discount: Callable[[int], int]) -> int:
    subtotal = sum(line_cost(price, quantity) for price, quantity in lines)
    deduction = discount(subtotal)
    if not 0 <= deduction <= subtotal:
        raise ValueError("Invalid deduction")
    return subtotal - deduction


if __name__ == "__main__":
    print(solve([(350, 2), (100, 1)], discount=lambda amount: amount // 10))
