def solve(team: tuple[str, ...]) -> tuple[str, list[str]]:
    first, *middle, last = team
    return f"{first} to {last}", middle
