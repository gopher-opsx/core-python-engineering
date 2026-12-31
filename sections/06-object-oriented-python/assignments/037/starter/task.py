def earn(cents: int) -> int:
    # TODO Return points for this purchase.
    raise NotImplementedError


class Wallet:
    def __init__(self) -> None:
        self.points = 0

    def add(self, cents: int) -> None:
        # TODO Update the running points.
        raise NotImplementedError


def solve(purchases: list[int]) -> int:
    wallet = Wallet()
    for amount in purchases:
        wallet.add(amount)
    return wallet.points
