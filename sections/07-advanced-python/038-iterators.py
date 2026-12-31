class Countdown:
    def __init__(self, count):
        self.remaining = count

    def __iter__(self):
        return self

    def __next__(self):
        if self.remaining <= 0:
            raise StopIteration
        self.remaining -= 1
        return self.remaining + 1


cursor = Countdown(3)
print(next(cursor))
print(list(cursor))
print(list(cursor))
