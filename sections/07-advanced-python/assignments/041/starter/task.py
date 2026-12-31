from contextlib import contextmanager


@contextmanager
def solve(settings, mode):
    # TODO Keep the original value and set the temporary mode.
    raise NotImplementedError
    try:
        yield
    finally:
        # TODO Restore the previous mode here, even after a failure.
        pass
