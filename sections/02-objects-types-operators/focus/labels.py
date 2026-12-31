hostname = "app-server-01"
service = hostname[4:10]
sample = hostname[::2]
print("Sample:", sample)
print(f"Ticket: {service.upper()}-{hostname[-2:]}")
