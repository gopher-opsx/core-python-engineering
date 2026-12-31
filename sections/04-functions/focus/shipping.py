def shipping_fee(subtotal: int, *, free_at: int, fee: int) -> int:
    """Return the shipping charge in cents for a nonempty order."""
    if subtotal <= 0:
        raise ValueError("Subtotal must be positive")
    if free_at <= 0 or fee < 0:
        raise ValueError("Invalid shipping policy")
    if subtotal >= free_at:
        return 0
    return fee


def quote(subtotal: int, *, free_at: int, fee: int) -> int:
    charge = shipping_fee(subtotal, free_at=free_at, fee=fee)
    return subtotal + charge


def main() -> None:
    for subtotal in [4999, 5000, 0]:
        try:
            total = quote(subtotal, free_at=5000, fee=400)
        except ValueError as error:
            print(f"Rejected: {error}")
        else:
            print(f"{subtotal} cents -> {total} cents")


if __name__ == "__main__":
    main()
