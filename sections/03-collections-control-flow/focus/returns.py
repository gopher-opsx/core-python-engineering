def main() -> None:
    arrivals = ["Dune", "Emma", "Dune"]
    pending = arrivals.copy()
    pending.append("Jazz")
    pending.extend(["Emma", "Home"])
    checked = pending.pop(0)
    first_pair = pending[:2]
    print("Checked:", checked)
    print("Next two:", first_pair)
    print("Pending:", pending)
    print("Shelf view:", sorted(pending))
    print("Original:", arrivals)


if __name__ == "__main__":
    main()
