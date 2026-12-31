class Stock:
    def __init__(self, count: int) -> None:
        self.count = count

    # TODO Add unit and clean here.
    unit = "pcs"

    @staticmethod
    def clean(text: str) -> str:
        return text.strip()

    @classmethod
    def parse(cls, text: str):
        return cls(int(cls.clean(text)))

    def label(self) -> str:
        return f"{self.count} {self.unit}"


def solve(raw: str) -> str:
    return Stock.parse(raw).label()
