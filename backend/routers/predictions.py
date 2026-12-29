from collections import defaultdict
from fastapi import APIRouter, Depends

from backend.database import expenses_col
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/predictions", tags=["Predictions"])


@router.get("/next-month")
def predict_next_month(family_id: str, current_user: dict = Depends(get_current_user)):
    docs = list(expenses_col.find({"family_id": family_id}))
    if not docs:
        return {"status": "insufficient_data", "months_available": 0}

    # Group total expenses by YYYY-MM
    monthly_map = defaultdict(float)
    for d in docs:
        month_key = str(d["expense_date"])[:7]  # "YYYY-MM"
        monthly_map[month_key] += float(d["amount"])

    sorted_months = sorted(monthly_map.items())
    monthly_totals = [{"month": m, "amount": round(a, 2)} for m, a in sorted_months]

    if len(sorted_months) < 3:
        return {
            "status": "insufficient_data",
            "months_available": len(sorted_months),
            "monthly_totals": monthly_totals,
        }

    # Ordinary Least Squares Linear Regression (pure Python)
    n = len(sorted_months)
    xs = list(range(n))
    ys = [a for _, a in sorted_months]
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n

    denom = sum((x - mean_x) ** 2 for x in xs)
    slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / denom if denom else 0.0
    intercept = mean_y - slope * mean_x

    lr_forecast = max(0.0, slope * n + intercept)
    moving_avg_3m = sum(ys[-3:]) / 3.0

    return {
        "status": "ok",
        "months_available": n,
        "linear_regression_forecast": round(lr_forecast, 2),
        "three_month_moving_average": round(moving_avg_3m, 2),
        "monthly_totals": monthly_totals,
    }