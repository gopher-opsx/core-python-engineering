class PortError(Exception):
    pass


def solve(text):
    try:
        port = int(text)
    except ValueError as cause:
        raise PortError("invalid port") from cause
    if not 1 <= port <= 65535:
        raise PortError("port out of range")
    return port
