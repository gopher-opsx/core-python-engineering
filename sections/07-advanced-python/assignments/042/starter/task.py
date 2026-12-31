from dataclasses import dataclass


@dataclass(frozen=True)
class Route:
    origin: str
    destination: str

    def __str__(self) -> str:
        # TODO Render the route.
        raise NotImplementedError


def solve(a, b):
    return Route(a, b)
