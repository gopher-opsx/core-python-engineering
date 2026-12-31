def solve(kind: str, minutes: int) -> tuple[str, str]:
    match kind:
        case "cold":
            place = "chiller"
        case _:
            place = "shelf"
    if minutes >= 60:
        state = "late"
    elif minutes >= 30:
        state = "watch"
    else:
        state = "ok"
    return place, state
