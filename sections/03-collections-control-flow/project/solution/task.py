def solve(
    rows: list[tuple[str, int]], expected: set[str], minimum: int
) -> tuple[dict[str, int], list[str], list[str]]:
    totals: dict[str, int] = {}
    for name, units in rows:
        totals[name] = totals.get(name, 0) + units
    low = sorted([name for name in totals if totals[name] < minimum])
    missing = sorted(expected - set(totals))
    return totals, low, missing


if __name__ == "__main__":
    print(solve([("tea", 2), ("rice", 0), ("tea", 3)], {"tea", "rice", "oil"}, 5))
