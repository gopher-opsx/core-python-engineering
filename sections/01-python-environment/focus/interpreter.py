import sys

isolated = sys.prefix != sys.base_prefix
print("Project environment:", isolated)
print("Python:", sys.version.split()[0])
