def solve(number: int) -> int:
    if number < 10:
        return number
    return number % 10 + solve(number // 10)
