from contextlib import contextmanager

events = []


@contextmanager
def lease():
    events.append("reserve")
    try:
        yield "desk"
    finally:
        events.append("release")


try:
    with lease() as place:
        events.append(place)
        raise ValueError("cancelled")
except ValueError as error:
    events.append(str(error))
print(events)
