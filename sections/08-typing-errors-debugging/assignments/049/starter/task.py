def solve(balance, amounts):
    for amount in amounts:
        # TODO Investigate negative refunds.
        balance += amount
    return balance
