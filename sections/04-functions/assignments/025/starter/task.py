# Supplied rejection helper. Decide when to call it.
def reject() -> None:
    raise ValueError("Invalid input")


def line_total(price: int, units: int) -> int:
    raise NotImplementedError


def invoice(lines: list[tuple[int, int]], *, voucher: int) -> int:
    raise NotImplementedError
