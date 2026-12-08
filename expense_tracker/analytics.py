"""Analytics, aggregation, and budget status calculations."""

from expense_tracker.models import Expense


def filter_by_month(expenses: list[Expense], month_prefix: str) -> list[Expense]:
    """Return expenses matching YYYY-MM prefix, or all if prefix is empty."""
    if not month_prefix:
        return list(expenses)
    return [exp for exp in expenses if exp.date.startswith(month_prefix)]


def total_spend(expenses: list[Expense]) -> float:
    """Return total amount across given expenses."""
    return round(sum(exp.amount for exp in expenses), 2)


def category_totals(expenses: list[Expense]) -> dict[str, float]:
    """Aggregate spending per category sorted descending by amount."""
    totals: dict[str, float] = {}
    for exp in expenses:
        totals[exp.category] = round(totals.get(exp.category, 0.0) + exp.amount, 2)
    return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))


def top_expenses(expenses: list[Expense], limit: int = 5) -> list[Expense]:
    """Return top N expenses sorted descending by amount."""
    return sorted(expenses, key=lambda exp: exp.amount, reverse=True)[:limit]


def check_budget_alerts(
    expenses: list[Expense], budgets: dict[str, float]
) -> list[str]:
    """Return warning messages for categories exceeding or nearing budgets."""
    totals = category_totals(expenses)
    alerts: list[str] = []
    for category, limit in sorted(budgets.items()):
        spent = totals.get(category, 0.0)
        if limit <= 0:
            continue
        ratio = (spent / limit) * 100
        if spent > limit:
            over = round(spent - limit, 2)
            alerts.append(
                f"OVER BUDGET: {category} spent {spent:.2f} / {limit:.2f} (+{over:.2f})"
            )
        elif ratio >= 80:
            alerts.append(
                f"WARNING: {category} at {ratio:.1f}% of budget ({spent:.2f} / {limit:.2f})"
            )
    return alerts


def format_summary_report(
    expenses: list[Expense],
    budgets: dict[str, float],
    month_prefix: str = "",
) -> str:
    """Build a human-readable summary report string."""
    scoped = filter_by_month(expenses, month_prefix)
    label = month_prefix if month_prefix else "All Time"
    grand_total = total_spend(scoped)
    lines = [
        f"=== Expense Summary ({label}) ===",
        f"Total Entries : {len(scoped)}",
        f"Total Spend   : {grand_total:.2f}",
        "",
        "Category Breakdown:",
    ]
    cats = category_totals(scoped)
    if not cats:
        lines.append("  No expenses recorded.")
    else:
        for cat, amt in cats.items():
            pct = (amt / grand_total * 100) if grand_total else 0.0
            limit_info = f" / Budget: {budgets[cat]:.2f}" if cat in budgets else ""
            lines.append(f"  - {cat:<14} {amt:>8.2f} ({pct:5.1f}%){limit_info}")

    alerts = check_budget_alerts(scoped, budgets)
    if alerts:
        lines.extend(["", "Budget Alerts:"])
        lines.extend(f"  * {msg}" for msg in alerts)
    return "\n".join(lines)
