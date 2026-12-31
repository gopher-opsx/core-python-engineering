class Positive:
    def __set_name__(self, owner, name):
        self.key = "_" + name

    def __get__(self, obj, owner=None):
        if obj is None:
            return self
        return vars(obj)[self.key]

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError("positive units required")
        vars(obj)[self.key] = value


class Box:
    units = Positive()


box = Box()
box.units = 3
vars(box)["units"] = 99
print(box.units)
print(vars(box))
