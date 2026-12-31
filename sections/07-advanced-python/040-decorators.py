from functools import wraps


def tidy(fn):
    @wraps(fn)
    def wrapper(text):
        text = text.strip()
        return fn(text)

    return wrapper


@tidy
def badge(text):
    return f"[{text}]"


print(badge.__name__)
print(badge("  A  "))
print(badge.__wrapped__("  A  "))
