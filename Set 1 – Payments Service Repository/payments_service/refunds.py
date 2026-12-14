def validate_refund(amount: float, original_amount: float) -> bool:
    """Return whether a refund is positive and does not exceed the payment."""
    return 0 < amount <= original_amount
