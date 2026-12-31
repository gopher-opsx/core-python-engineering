from dataclasses import dataclass


def net(amount: int, fee: int) -> int:
    return amount - fee


@dataclass
class Account:
    balance: int = 0

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Invalid deposit")
        self.balance += amount


account = Account()
account.deposit(net(100, 4))
account.deposit(net(50, 2))
print("Balance:", account.balance)
