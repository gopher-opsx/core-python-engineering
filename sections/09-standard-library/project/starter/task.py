# Prepared SQL for the grouping operation. Include both columns in visits.
GROUP_TOTALS = "SELECT room,SUM(count) FROM visits GROUP BY room HAVING SUM(count)>=?"


def solve(text, minimum):
    # TODO Implement the contract in README.md.
    raise NotImplementedError


if __name__ == "__main__":
    print(solve("room,count\nA,2\nB,1\nA,3\n", 2))
