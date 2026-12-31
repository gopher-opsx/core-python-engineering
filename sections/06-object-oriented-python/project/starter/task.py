from dataclasses import dataclass


# Supplied rejection helper. Decide when to call it.
def reject() -> None:
    raise ValueError("Invalid input")


@dataclass
class Asset:
    code: str
    available: bool = True


class Register:
    def __init__(self) -> None:
        self.assets: dict[str, Asset] = {}

    def apply(self, action: str, code: str) -> None:
        # TODO Check the requested operation and update one record.
        raise NotImplementedError


def solve(events: list[tuple[str, str]]) -> list[str]:
    register = Register()
    for action, code in events:
        register.apply(action, code)
    # TODO Report available codes.
    raise NotImplementedError


if __name__ == "__main__":
    print(solve([("register", "C"), ("register", "B"), ("borrow", "C")]))
