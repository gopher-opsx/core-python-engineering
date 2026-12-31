from collections import Counter, defaultdict, deque
from datetime import datetime, UTC
from itertools import islice
from uuid import uuid5, NAMESPACE_URL
import hashlib
import re

queue = deque(["a1", "bad", "a2", "b1"])
groups = defaultdict(list)
while queue:
    ticket = queue.popleft()
    if re.fullmatch("[a-z][0-9]", ticket):
        groups[ticket[0]].append(ticket)
counts = Counter(k for k, items in groups.items() for _ in items)
sample = list(islice(groups["a"], 1))
print(counts.most_common(1), sample)
stamp = datetime.fromtimestamp(0, UTC)
print(
    stamp.date(),
    uuid5(NAMESPACE_URL, "tea").version,
    len(hashlib.sha256(b"tea").digest()),
)
