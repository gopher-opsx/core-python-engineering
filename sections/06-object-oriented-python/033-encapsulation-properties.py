class Speaker:
    def __init__(self, level: int) -> None:
        self.level = level

    @property
    def level(self) -> int:
        return self._level

    @level.setter
    def level(self, value: int) -> None:
        if not 0 <= value <= 10:
            raise ValueError("Outside range")
        self._level = value


speaker = Speaker(4)
try:
    speaker.level = 11
except ValueError:
    print("Rejected")
print("Retained:", speaker.level)
