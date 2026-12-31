def solve(pin: str, running: str, editor: str = "3.14.7") -> tuple[bool, bool]:
    matches = pin == running
    agrees = running == editor
    return matches, agrees


if __name__ == "__main__":
    print(solve("3.14.7", "3.14.7", "3.14.6"))
