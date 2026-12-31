def main() -> None:
    queue = ["Rain"]
    remote = queue
    saved = queue.copy()
    print("Equal titles:", queue == saved)
    print("Same list:", queue is saved)
    remote.append("Wind")
    print("Player:", queue)
    remote = ["Sun"]
    print("Remote:", remote)
    print("Saved:", saved)


if __name__ == "__main__":
    main()
