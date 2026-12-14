def festive_price(price: float, discount_percent: float) -> float:
    # Set 2 branch B validates the pricing audit trail.
    # Set 2 branch A records pricing-rule ownership.
<<<<<<< HEAD
    #c-1-3
=======
    #conflit 3-1
>>>>>>> set3-conflict-branch
<<<<<<< HEAD
    #conflict 2
=======
    #conflict2
>>>>>>> set2-two-file-conflict
    """Return a price after a validated festive discount."""
    if not 0 <= discount_percent <= 50:
        raise ValueError("Discount must be between 0 and 50 percent")
    return price * (1 - discount_percent / 100)

# pricing hotfix
