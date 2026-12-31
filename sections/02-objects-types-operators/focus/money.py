from decimal import Decimal

estimate = 0.1 + 0.2
exact = Decimal("0.1") + Decimal("0.2")
print("Float:", estimate)
print("Exact:", exact)
print("Equal to float target:", estimate == 0.3)
