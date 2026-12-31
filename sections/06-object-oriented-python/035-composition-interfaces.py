from abc import ABC, abstractmethod


class Rule(ABC):
    @abstractmethod
    def apply(self, value: int) -> int: ...


class Half(Rule):
    def apply(self, value: int) -> int:
        return value // 2


class Desk:
    def __init__(self, rule: Rule) -> None:
        self.rule = rule

    def quote(self, price: int) -> int:
        return self.rule.apply(price)


policy = Half()
desk = Desk(policy)
print("Quote:", desk.quote(90))
