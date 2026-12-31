def solve(tickets: int, price: int, guests: int = 0) -> int:
    paying = tickets - guests
    return paying * price


if __name__ == "__main__":
    print(solve(7, 9, 2))
