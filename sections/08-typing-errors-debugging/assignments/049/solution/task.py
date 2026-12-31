def solve(balance, amounts):
    for amount in amounts:
        if amount > 0:
            balance += amount
    return balance
