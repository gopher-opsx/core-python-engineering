from dataclasses import dataclass


@dataclass
class Asset:
    code: str
    available: bool = True


class Register:
    def __init__(self) -> None:
        self.assets: dict[str, Asset] = {}

    def apply(self, action: str, code: str) -> None:
        if action == "register" and code not in self.assets:
            self.assets[code] = Asset(code)
            return
        asset = self.assets.get(code)
        if (
            asset is None
            or action not in ("borrow", "return")
            or asset.available != (action == "borrow")
        ):
            raise ValueError("Invalid event")
        asset.available = action == "return"


def solve(events: list[tuple[str, str]]) -> list[str]:
    register = Register()
    for action, code in events:
        register.apply(action, code)
    available = [code for code, item in register.assets.items() if item.available]
    return sorted(available)


if __name__ == "__main__":
    print(solve([("register", "C"), ("register", "B"), ("borrow", "C")]))
