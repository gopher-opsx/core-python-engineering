def line_total(price: int, units: int) -> int:
    if price < 0 or units <= 0:
        raise ValueError("Invalid order line")
    return price * units


def invoice(lines: list[tuple[int, int]], *, voucher: int) -> int:
    if voucher < 0:
        raise ValueError("Negative voucher")
    subtotal = sum(line_total(price, units) for price, units in lines)
    return max(0, subtotal - voucher)
