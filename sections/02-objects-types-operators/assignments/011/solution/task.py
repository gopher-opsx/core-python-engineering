from copy import deepcopy


def solve(plan: list[list[str]]) -> list[list[str]]:
    backup = deepcopy(plan)
    plan[0].append("stretch")
    return backup
