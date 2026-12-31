import tomllib
import json
import csv
import os
from unittest.mock import patch
from io import StringIO


def select(env):
    defaults = tomllib.loads("limit=2")
    limit = int(env.get("LIMIT", defaults["limit"]))
    if limit < 1:
        raise ValueError("positive limit required")
    return limit


rows = list(csv.DictReader(StringIO("item\ntea\nmilk\nbread\n")))
with patch.dict(os.environ, LIMIT="1"):
    limit = select({"LIMIT": os.environ["LIMIT"]})
print(json.dumps(rows[:limit]), select({}))
