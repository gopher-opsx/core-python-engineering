from typing import Protocol, TypedDict, Literal


class Labelled(Protocol):
    def label(self) -> str: ...


class Parcel:
    def label(self) -> str:
        return "fragile"


class Job(TypedDict):
    mode: Literal["print", "skip"]


def first[T](items: list[T]) -> T:
    return items[0]


def render(item: Labelled) -> str:
    return item.label()


job: Job = {"mode": "print"}
if job["mode"] == "print":
    print(render(first([Parcel()])))
print(first([42]))
