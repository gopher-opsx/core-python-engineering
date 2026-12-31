def solve(rows, limit):
    for code, count in rows:
        if count < limit:
            yield code
