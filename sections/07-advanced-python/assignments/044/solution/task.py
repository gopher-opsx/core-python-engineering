def solve():
    class Handler:
        def __init_subclass__(cls, **kwargs):
            super().__init_subclass__(**kwargs)
            label = vars(cls).get("label")
            if not isinstance(label, str) or not label.strip():
                raise ValueError("label")

    return Handler
