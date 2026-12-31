class Trim:
    def __set_name__(self, owner, name):
        self.key = "_" + name

    def __get__(self, obj, owner=None):
        # TODO Read the stored field or expose the descriptor.
        raise NotImplementedError

    def __set__(self, obj, value):
        # TODO Normalize the input.
        raise NotImplementedError


class Contact:
    name = Trim()
    city = Trim()


def solve():
    return Contact()
