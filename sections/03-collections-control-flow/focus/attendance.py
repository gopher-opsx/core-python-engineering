booked = {"Ari", "Bo", "Kai"}
arrived = set(["Bo", "Bo", "Kai", "Sol"])
missing = booked - arrived
walk_ins = arrived - booked
print("Missing:", sorted(missing))
print("Walk-ins:", sorted(walk_ins))
print("Both:", sorted(booked & arrived))
