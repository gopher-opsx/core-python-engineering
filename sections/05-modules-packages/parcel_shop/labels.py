from .settings import PREFIX


def label(number: int) -> str:
    return f"{PREFIX}-{number:03}"
