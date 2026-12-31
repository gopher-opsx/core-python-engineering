def restock(counts: list[int], minimum: int) -> list[int]:
    orders: list[int] = []
    for count in counts:
        if count < minimum:
            orders.append(minimum - count)
    return orders
