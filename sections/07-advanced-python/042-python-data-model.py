from dataclasses import dataclass


@dataclass(frozen=True)
class Station:
    code: str

    def __str__(self):
        return self.code.lower()


a = Station("HQ")
b = Station("HQ")
print(a is b, a == b)
print(len({a, b}), str(a))
