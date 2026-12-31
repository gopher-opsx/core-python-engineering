from typing import Any

type Count = int


def twice(value: Count) -> Count:
    return value * 2


def display(count: Count | None) -> str:
    return "missing" if count is None else str(count)


raw: Any = "3"
print(display(twice(raw)))
print(display(twice(int(raw))))
print(display(None), display(0))
