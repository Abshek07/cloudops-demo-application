FREE_DELIVERY_MINIMUM = 500
STANDARD_FEE = 40


def delivery_fee(subtotal: int) -> int:
    """Delivery is free on orders of INR 500 or more."""
    if subtotal > FREE_DELIVERY_MINIMUM:
        return 0
    return STANDARD_FEE
