class Label:
    def render(self) -> str:
        return "box"


# TODO Define Express, Insured and Shipment here. Replace the placeholder function body.
class Express(Label):
    def render(self) -> str:
        return super().render() + " express"


class Insured(Label):
    def render(self) -> str:
        return super().render() + " insured"


class Shipment(Express, Insured):
    pass


def solve() -> str:
    return Shipment().render()
