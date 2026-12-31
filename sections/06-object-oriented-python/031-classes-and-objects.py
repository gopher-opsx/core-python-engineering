class Pass:
    def __init__(self, rides: int) -> None:
        self.remaining = rides

    def board(self) -> None:
        if self.remaining > 0:
            self.remaining -= 1


first = Pass(3)
second = Pass(3)
first.board()
print("First:", first.remaining)
print("Second:", second.remaining)
