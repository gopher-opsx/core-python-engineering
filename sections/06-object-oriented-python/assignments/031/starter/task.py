class Bookmark:
    page: int

    def __init__(self, page: int) -> None:
        # TODO Store page.
        raise NotImplementedError

    def advance(self) -> None:
        # TODO Move ahead.
        raise NotImplementedError


def solve(page: int) -> tuple[int, int]:
    a, b = Bookmark(page), Bookmark(page)
    a.advance()
    return a.page, b.page
