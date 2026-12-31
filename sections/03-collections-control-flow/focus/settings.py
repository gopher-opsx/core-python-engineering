defaults = {"copies": 1, "paper": "A4"}
request = {"copies": 0}
job = {**defaults, **request}
print("Copies:", job["copies"])
print("Paper:", job["paper"])
print("Tray:", job.get("tray", "auto"))
