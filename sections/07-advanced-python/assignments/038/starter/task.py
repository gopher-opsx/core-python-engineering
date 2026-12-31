class Tickets:
    def __init__(self, start, end):
        self.current, self.end = start, end

    def __iter__(self):
        return self

    def __next__(self):
        # TODO Issue one ticket.
        raise NotImplementedError


def solve(start, end):
    return Tickets(start, end)
