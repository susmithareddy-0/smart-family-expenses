from datetime import datetime, timezone
from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from pymongo.errors import DuplicateKeyError

from backend.database import income_col, notifications_col
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/income", tags=["Income"])


class IncomeCreate(BaseModel):
    family_id: str
    amount: float
    source: str
    income_date: str  # Format: YYYY-MM-DD


@router.post("/", status_code=status.HTTP_201_CREATED)
def add_income(payload: IncomeCreate, current_user: dict = Depends(get_current_user)):
    doc = {
        "family_id": payload.family_id,
        "user_id": current_user["id"],
        "amount": float(payload.amount),
        "source": payload.source,
        "income_date": payload.income_date,
        "created_at": datetime.now(timezone.utc),
    }
    result = income_col.insert_one(doc)

    # Duplicate-free notification key
    event_key = (
        f"income:{payload.family_id}:{current_user['id']}:"
        f"{payload.source}:{payload.income_date}:{float(payload.amount)}"
    )
    notification_created = False
    try:
        notifications_col.insert_one({
            "event_key": event_key,
            "family_id": payload.family_id,
            "message": f"Income added: {payload.amount} from {payload.source} on {payload.income_date}",
            "created_at": datetime.now(timezone.utc),
        })
        notification_created = True
    except DuplicateKeyError:
        notification_created = False

    return {
        "id": str(result.inserted_id),
        "family_id": doc["family_id"],
        "amount": doc["amount"],
        "source": doc["source"],
        "income_date": doc["income_date"],
        "notification_created": notification_created,
    }