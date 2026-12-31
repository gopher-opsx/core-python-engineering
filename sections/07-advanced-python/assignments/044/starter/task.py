# Supplied rejection helper. Decide when to call it.
def reject() -> None:
    raise ValueError("Invalid input")


def solve():
    class Handler:
        def __init_subclass__(cls, **kwargs):
            super().__init_subclass__(**kwargs)
            # TODO Validate the new definition.
            raise NotImplementedError

    return Handler
