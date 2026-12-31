stages = {}


# Supplied rejection helper. Decide when to call it.
def reject() -> None:
    raise ValueError("Invalid input")


def stage(name):
    def register(fn):
        # TODO Reject duplicates and save the function.
        raise NotImplementedError
        return fn

    return register


@stage("strip")
def trim(rows):
    return (row.strip() for row in rows)


@stage("upper")
def upper(rows):
    # TODO Transform each row lazily.
    raise NotImplementedError


@stage("nonempty")
def keep(rows):
    # TODO Filter empty strings.
    raise NotImplementedError


def solve(rows, names):
    stream = rows
    for name in names:
        # TODO Look up and attach a stage.
        raise NotImplementedError
    return list(stream)


if __name__ == "__main__":
    print(solve([" tea ", " "], ["strip", "nonempty", "upper"]))
