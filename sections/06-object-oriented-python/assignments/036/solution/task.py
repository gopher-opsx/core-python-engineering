from dataclasses import dataclass, field


@dataclass
class Trip:
    name: str
    # TODO Supply a per-instance list factory instead of this shared placeholder.
    items: list[str] = field(default_factory=list)


def solve(name: str) -> tuple[list[str], list[str]]:
    first, second = Trip(name), Trip(name)
    first.items.append("hat")
    return first.items, second.items
