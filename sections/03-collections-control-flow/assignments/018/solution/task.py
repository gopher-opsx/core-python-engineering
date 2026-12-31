def solve(log: list[int]) -> tuple[int, int]:
    minutes = sessions = 0
    for value in log:
        if value < 0:
            break
        if value == 0:
            continue
        minutes += value
        sessions += 1
    return minutes, sessions
