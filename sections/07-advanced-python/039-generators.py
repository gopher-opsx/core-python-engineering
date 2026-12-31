def positives(rows):
    for value in rows:
        print("read", value)
        if value > 0:
            yield value


stream = positives([-2, 4, 7])
print("ready")
print("first", next(stream))
print("rest", list(stream))
