def badge(name: str | None) -> str:
    """Return a printable name even for anonymous attendees."""
    if name is None:
        return "Guest"
    return name.strip() or "Guest"


for raw in (None, "  ", " Ada "):
    print(badge(raw))
