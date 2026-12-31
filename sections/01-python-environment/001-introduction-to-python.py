def calculate_total(price: float, quantity: int) -> float:
    subtotal = price * quantity
    tax = subtotal * 0.10
    total = subtotal + tax

    return total


def main() -> None:
    price = 100.0
    quantity = 3

    total = calculate_total(price, quantity)

    print(f"Total: {total:.2f}")


if __name__ == "__main__":
    main()
