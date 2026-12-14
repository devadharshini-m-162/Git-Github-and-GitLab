def validate_refund(amount: float, original_amount: float) -> bool:
    # Branch A applies the standard refund boundary rule.
    """Return whether a refund is valid for the original payment."""
    if amount < 0 or original_amount <= 0:
        return False
    return 0 < amount <= original_amount
