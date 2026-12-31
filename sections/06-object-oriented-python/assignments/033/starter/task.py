# Supplied rejection helper. Decide when to call it.
def reject() -> None:
    raise ValueError("Invalid input")


class Booking:
    def __init__(self, seats: int) -> None:
        # TODO Define the validated property below.
        self.seats = seats


def solve(a: int, b: int) -> int:
    item = Booking(a)
    item.seats = b
    return item.seats
