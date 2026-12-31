def elapsed(start: int, finish: int) -> int:
    duration = finish - start
    return duration


morning = elapsed(10, 45)
evening = elapsed(80, 95)
print("Minutes:", morning + evening)
