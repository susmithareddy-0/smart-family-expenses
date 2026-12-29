from datetime import date
from collections import defaultdict
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from backend.models.models import Expense

def predict_next_month(db: Session, family_id: int, user_id: int) -> dict:
    # Query only visible expenses (shared + current user's private)
    rows = (
        db.query(Expense.expense_date, Expense.amount)
        .filter(
            Expense.family_id == family_id,
            or_(
                Expense.visibility == "shared",
                and_(Expense.visibility == "private", Expense.user_id == user_id),
            ),
        )
        .all()
    )

    if not rows:
        return {"status": "insufficient_data", "message": "No historical expenses found."}

    monthly_totals = defaultdict(float)
    for r in rows:
        month_key = r.expense_date.strftime("%Y-%m")
        monthly_totals[month_key] += float(r.amount)

    sorted_months = sorted(monthly_totals.items())

    # Integrity rule: never fabricate predictions when history is too short
    if len(sorted_months) < 3:
        return {
            "status": "insufficient_data",
            "months_available": len(sorted_months),
            "message": "Need at least 3 months of real history to forecast next month's expenses.",
        }

    # Simple linear regression (Ordinary Least Squares) in pure Python
    n = len(sorted_months)
    x_vals = list(range(n))
    y_vals = [val for _, val in sorted_months]

    x_mean = sum(x_vals) / n
    y_mean = sum(y_vals) / n

    numerator = sum((x - x_mean) * (y - y_mean) for x, y in zip(x_vals, y_vals))
    denominator = sum((x - x_mean) ** 2 for x in x_vals)
    slope = numerator / denominator if denominator != 0 else 0.0
    intercept = y_mean - slope * x_mean

    predicted = max(0.0, slope * n + intercept)
    moving_avg = sum(y_vals[-3:]) / 3

    return {
        "status": "ok",
        "months_used": n,
        "predicted_next_month_linear": round(predicted, 2),
        "baseline_3_month_avg": round(moving_avg, 2),
        "history": [
            {"month": month, "total": round(total, 2)}
            for month, total in sorted_months
        ],
    }