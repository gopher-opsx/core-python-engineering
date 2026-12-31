from copy import deepcopy

original = [["tea"]]
draft = original.copy()
snapshot = deepcopy(original)
draft[0].append("milk")
print("Original:", original)
print("Snapshot:", snapshot)
