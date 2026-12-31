from dataclasses import dataclass


@dataclass(frozen=True)
class Route:
    origin: str
    destination: str

    def __str__(self) -> str:
        return f"{self.origin}->{self.destination}"


def solve(a, b):
    return Route(a, b)
