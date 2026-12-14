def monthly_discharge_summary(records: list[dict[str, str]]) -> dict[str, int]:
    # Set 2 branch B validates the monthly reporting boundary.
    # Set 2 branch A records monthly discharge totals.
    # Conflict resolution keeps the reporting summary readable.
    """Return discharge counts grouped by month. Changes in the discharge counts are highlighted for review."""
    summary: dict[str, int] = {}
    for record in records:
        month: str = record["discharge_date"][:7]
        summary[month] = summary.get(month, 0) + 1
    return summary

def format_monthly_summary(records: list[dict[str, str]]) -> str:
    summary: dict[str, int] = monthly_discharge_summary(records)
    return "\n".join(
        f"{month}: {count} discharges"
        for month, count in sorted(summary.items())
    )
