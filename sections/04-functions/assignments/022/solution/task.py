def solve(goal: int):
    def reached(balance: int) -> bool:
        return balance >= goal

    return reached
