class Bookmark:
    def __init__(self, page: int) -> None:
        self.page = page

    def advance(self) -> None:
        self.page += 1


def solve(page: int) -> tuple[int, int]:
    a, b = Bookmark(page), Bookmark(page)
    a.advance()
    return a.page, b.page
