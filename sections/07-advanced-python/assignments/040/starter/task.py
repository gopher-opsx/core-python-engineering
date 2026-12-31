import functools


def solve(fn, log):
    @functools.wraps(fn)
    def measured(*args, **kwargs):
        # TODO Record and delegate.
        raise NotImplementedError

    return measured
