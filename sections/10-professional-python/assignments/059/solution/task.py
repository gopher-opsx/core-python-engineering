def solve(left, right):
    return sorted(k for k in left.keys() | right.keys() if left.get(k) != right.get(k))
