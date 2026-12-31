class Trim:
    def __set_name__(self, owner, name):
        self.key = "_" + name

    def __get__(self, obj, owner=None):
        return self if obj is None else vars(obj)[self.key]

    def __set__(self, obj, value):
        vars(obj)[self.key] = value.strip()


class Contact:
    name = Trim()
    city = Trim()


def solve():
    return Contact()
