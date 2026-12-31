import traceback
import inspect


def mean(values):
    return sum(values) / len(values)


def report(values):
    return mean(values) if values else None


try:
    mean([])
except ZeroDivisionError as error:
    frame = traceback.extract_tb(error.__traceback__)[-1]
    print(frame.name, type(error).__name__, inspect.signature(mean))
print(report([]), report([0]), report([2, 4]))
