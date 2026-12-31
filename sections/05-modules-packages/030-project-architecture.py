from shift_app.service import estimate


def main() -> None:
    report = estimate("6", 12)
    print(report)


if __name__ == "__main__":
    main()
