class Booking:
    def __init__(self, seats: int) -> None:
        # TODO Define the validated property below.
        self.seats = seats

    @property
    def seats(self) -> int:
        return self._seats

    @seats.setter
    def seats(self, value: int) -> None:
        if value <= 0:
            raise ValueError("Positive seats required")
        self._seats = value


def solve(a: int, b: int) -> int:
    item = Booking(a)
    item.seats = b
    return item.seats
