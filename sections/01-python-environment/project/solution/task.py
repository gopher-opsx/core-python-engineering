import sys


def summary(path: str, version: str, isolated: bool, match: bool) -> str:
    return f"{path} {version} isolated={isolated} match={match}"


def solve(path: str, running: str, current: str, base: str, requested: str) -> str:
    isolated = current != base
    match = running == requested
    return summary(path, running, isolated, match)


if __name__ == "__main__":
    print(
        solve(
            sys.executable,
            sys.version.split()[0],
            sys.prefix,
            sys.base_prefix,
            "3.14.7",
        )
    )
