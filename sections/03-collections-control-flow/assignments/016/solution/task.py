def solve(kit: list[str], scans: list[str]) -> tuple[list[str], list[str]]:
    needed = set(kit)
    found = set(scans)
    return sorted(needed - found), sorted(found - needed)
