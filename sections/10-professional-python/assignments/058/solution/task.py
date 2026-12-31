import logging


def solve(rows, logger: logging.Logger):
    count = 0
    for i, email in enumerate(rows):
        if "@" in email:
            count += 1
        else:
            logger.warning("invalid row %d", i)
    return count
