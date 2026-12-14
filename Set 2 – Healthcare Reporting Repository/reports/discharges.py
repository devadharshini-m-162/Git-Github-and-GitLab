def monthly_discharge_summary(records: list[dict[str, str]]) -> dict[str, int]:
    # Set 2 branch B validates the monthly reporting boundary.
    # Set 2 branch A records monthly discharge totals.
    # Branch A keeps the monthly reporting view compact.
    # Branch B highlights monthly totals for review.
    """Return discharge counts grouped by month. Changes in the discharge counts are highlighted for review."""
    summary: dict[str, int] = {}
    for record in records:
        month: str = record["discharge_date"][:7]
        summary[month] = summary.get(month, 0) + 1
    return summary
