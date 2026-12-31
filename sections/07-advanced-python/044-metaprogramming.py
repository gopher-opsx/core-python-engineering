formats = {}


class Export:
    def __init_subclass__(cls, *, key, **kwargs):
        super().__init_subclass__(**kwargs)
        if key in formats:
            raise ValueError(key)
        formats[key] = cls


class Upper(Export, key="upper"):
    def render(self, text):
        return text.upper()


print(sorted(formats))
print(formats["upper"]().render("invoice"))
