hours = 48
category = "billing"
if hours >= 48:
    priority = "urgent"
elif hours >= 24:
    priority = "review"
else:
    priority = "normal"
match category:
    case "billing":
        desk = "accounts"
    case _:
        desk = "general"
print("Desk:", desk)
print("Priority:", priority)
