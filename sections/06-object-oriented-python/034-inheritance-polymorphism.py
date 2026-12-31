class Base:
    def render(self) -> str:
        return "report"


class Signed(Base):
    def render(self) -> str:
        return super().render() + " signed"


class Dated(Base):
    def render(self) -> str:
        return super().render() + " dated"


class Final(Signed, Dated):
    pass


order = [c.__name__ for c in Final.__mro__]
print("Order:", order)
print(Final().render())
