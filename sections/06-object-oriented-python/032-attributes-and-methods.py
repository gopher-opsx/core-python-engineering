class Parcel:
    unit = "kg"

    def __init__(self, weight: int) -> None:
        self.weight = weight

    @classmethod
    def parse(cls, text: str):
        return cls(int(text))

    @staticmethod
    def valid(weight: int) -> bool:
        return weight > 0

    def label(self) -> str:
        return f"{self.weight} {self.unit}"


parcel = Parcel.parse("8")
action = parcel.label
print("Bound:", action.__self__ is parcel)
print(action(), Parcel.valid(parcel.weight))
