import pdb
from io import StringIO


def charge(total, amount):
    return total - amount


print("remaining", charge(12, 15))
log = StringIO()
session = pdb.Pdb(
    stdin=StringIO("p amount > total\ncontinue\n"), stdout=log, readrc=False
)
session.runcall(charge, 12, 15)
print("over limit", "True" in log.getvalue())
