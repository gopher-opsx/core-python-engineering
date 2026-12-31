stages = {}


def stage(name):
    def register(fn):
        if name in stages:
            raise ValueError(name)
        stages[name] = fn
        return fn

    return register


@stage("strip")
def trim(rows):
    return (row.strip() for row in rows)


@stage("upper")
def upper(rows):
    return (row.upper() for row in rows)


@stage("nonempty")
def keep(rows):
    return (row for row in rows if row)


def solve(rows, names):
    stream = rows
    for name in names:
        if name not in stages:
            raise ValueError(name)
        stream = stages[name](stream)
    return list(stream)


if __name__ == "__main__":
    print(solve([" tea ", " "], ["strip", "nonempty", "upper"]))
