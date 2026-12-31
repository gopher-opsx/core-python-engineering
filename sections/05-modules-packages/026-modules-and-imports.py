import fare_rules
import fare_rules as second

print("Same module:", fare_rules is second)
print("Three riders:", second.cost(3))
