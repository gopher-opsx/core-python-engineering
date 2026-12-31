hour = 18
ticket = False
guest = True
open_now = 9 <= hour < 17
loose = open_now and ticket or guest
allowed = open_now and (ticket or guest)
print("Ungrouped:", loose)
print("Policy:", allowed)
