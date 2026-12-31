import logging
import sys

logger = logging.getLogger("orders")


def accept(raw: str, row: int) -> bool:
    try:
        units = int(raw)
    except ValueError:
        logger.warning("row=%d invalid units", row)
        return False
    if units <= 0:
        logger.warning("row=%d nonpositive units", row)
        return False
    logger.info("row=%d accepted", row)
    return True


if __name__ == "__main__":
    logging.basicConfig(
        stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s"
    )
    print(sum(accept(raw, i) for i, raw in enumerate(["2", "private", "0"])))
