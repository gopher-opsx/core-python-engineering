def solve(current: str, base: str, expected: str = "work") -> tuple[bool, bool]:
    isolated = current != base
    selected = current == expected
    return isolated, selected


if __name__ == "__main__":
    print(solve("work", "system", "training"))
