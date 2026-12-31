def solve(
    rows: list[tuple[str, int]], expected: set[str], minimum: int
) -> tuple[dict[str, int], list[str], list[str]]:
    # TODO Accumulate quantities, then build the two sorted lists and return the three results.
    raise NotImplementedError


if __name__ == "__main__":
    print(solve([("tea", 2), ("rice", 0), ("tea", 3)], {"tea", "rice", "oil"}, 5))
