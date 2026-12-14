def monthly_discharge_summary(records: list[dict[str, str]]) -> dict[str, int]:
    # Branch B highlights monthly totals for review.
    """Return discharge counts grouped by month."""
    summary: dict[str, int] = {}
    for record in records:
        month: str = record["discharge_date"][:7]
        summary[month] = summary.get(month, 0) + 1
    return summary
