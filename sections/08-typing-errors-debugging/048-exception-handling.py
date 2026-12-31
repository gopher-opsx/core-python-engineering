class Invalid(ValueError):
    pass


def parse(raw):
    try:
        number = int(raw)
    except ValueError as cause:
        raise Invalid("bad count") from cause
    else:
        return number


errors = []
for text in ["3", "x", "?"]:
    try:
        print(parse(text))
    except Invalid as error:
        errors.append(error)
if errors:
    try:
        raise ExceptionGroup("batch", errors)
    except* Invalid as group:
        print(len(group.exceptions), type(group.exceptions[0].__cause__).__name__)
    finally:
        print("batch closed")
