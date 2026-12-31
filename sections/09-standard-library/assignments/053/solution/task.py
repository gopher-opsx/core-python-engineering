from collections import Counter
import re


def solve(codes):
    counts = Counter(code for code in codes if re.fullmatch("[A-Z]{2}[0-9]{2}", code))
    return sorted(k for k, v in counts.items() if v >= 2)
