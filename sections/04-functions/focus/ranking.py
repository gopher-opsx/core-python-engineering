from collections.abc import Callable


def rank(
    rows: list[tuple[str, int]], key: Callable[[tuple[str, int]], int]
) -> list[tuple[str, int]]:
    return sorted(rows, key=key)


offers = [("Bus", 9), ("Rail", 5), ("Bike", 5)]
print("By price:", rank(offers, lambda row: row[1]))
print("Original:", offers)
