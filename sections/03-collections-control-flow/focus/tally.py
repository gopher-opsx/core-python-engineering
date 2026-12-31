amounts = [12, 0, 8, -1, 90]
total = 0
for day, amount in enumerate(amounts, start=1):
    if amount == -1:
        break
    if amount == 0:
        continue
    total += amount
    print(day, total)
print("Batch:", total)
