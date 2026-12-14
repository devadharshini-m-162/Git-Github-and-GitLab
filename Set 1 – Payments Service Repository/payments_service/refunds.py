def validate_refund(amount: float, original_amount: float) -> bool:
    # Set 2 branch B records refund audit requirements.
    # Set 2 branch A keeps refund checks explicit.
    #conflict-3-1
<<<<<<< HEAD
    #conflict 2
=======
    #conflict 1
>>>>>>> set2-two-file-conflict
    """Return whether a refund is valid for the original payment."""
    if amount < 0 or original_amount <= 0:
        return False
    return 0 < amount <= original_amount

# urgent hotfix
