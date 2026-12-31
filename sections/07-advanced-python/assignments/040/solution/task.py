import functools


def solve(fn, log):
    @functools.wraps(fn)
    def measured(*args, **kwargs):
        log.append(fn.__name__)
        return fn(*args, **kwargs)

    return measured
