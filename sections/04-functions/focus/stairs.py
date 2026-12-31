from functools import cache


@cache
def ways(steps: int) -> int:
    if steps <= 1:
        return 1
    return ways(steps - 1) + ways(steps - 2)


print("Routes:", ways(4))
print("Repeat:", ways(4))
print("Hits:", ways.cache_info().hits)
