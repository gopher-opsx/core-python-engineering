from dataclasses import dataclass, field


@dataclass
class Ticket:
    title: str
    tags: list[str] = field(default_factory=list)


one = Ticket("Issue")
two = Ticket("Issue")
print("Initially equal:", one == two)
one.tags.append("urgent")
print("Shared:", one.tags is two.tags)
print("Equal now:", one == two)
