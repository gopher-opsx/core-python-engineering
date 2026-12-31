class Stock:
    def __init__(self, count: int) -> None:
        self.count = count

    # TODO Add unit and clean here.
    @classmethod
    def parse(cls, text: str):
        # TODO Build an instance.
        raise NotImplementedError

    def label(self) -> str:
        # TODO Format the label.
        raise NotImplementedError


def solve(raw: str) -> str:
    return Stock.parse(raw).label()
