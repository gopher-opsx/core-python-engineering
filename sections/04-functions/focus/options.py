def sheets(pages: int, /, *, copies: int = 1) -> int:
    return copies * pages


print("Default:", sheets(8))
print("Named:", sheets(8, copies=3))
