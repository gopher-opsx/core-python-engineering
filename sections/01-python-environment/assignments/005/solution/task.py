def solve(pages: int, goal: int, previous: int = 0) -> float:
    completed = previous + pages
    return completed / goal * 100


if __name__ == "__main__":
    print(solve(3, 8, 2))
