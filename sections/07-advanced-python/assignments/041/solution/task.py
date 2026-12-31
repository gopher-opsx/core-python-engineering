from contextlib import contextmanager


@contextmanager
def solve(settings, mode):
    old = settings["mode"]
    settings["mode"] = mode
    try:
        yield
    finally:
        settings["mode"] = old
