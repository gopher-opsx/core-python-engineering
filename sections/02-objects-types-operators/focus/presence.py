limit = 0
configured = limit is not None
print("Is configured:", configured)
print("Truthy:", bool(limit))
print("With fallback:", limit or 10)
