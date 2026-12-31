readings = [2, 5, 5, 9]
eligible = [value * 10 for value in readings if value >= 5]
levels = {value for value in readings if value >= 5}
print("Eligible:", eligible)
print("Levels:", sorted(levels))
