def earn(cents: int) -> int:
    return cents // 100


class Wallet:
    def __init__(self) -> None:
        self.points = 0

    def add(self, cents: int) -> None:
        self.points += earn(cents)


def solve(purchases: list[int]) -> int:
    wallet = Wallet()
    for amount in purchases:
        wallet.add(amount)
    return wallet.points
