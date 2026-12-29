from datetime import datetime, timezone
from typing import Optional
from fastapi import APIRouter, Depends, status
from pydantic import BaseModel

from backend.database import expenses_col
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/expenses", tags=["Expenses"])


class ExpenseCreate(BaseModel):
    family_id: str
    amount: float
    category_id: int = 3
    visibility: str = "shared"
    expense_date: str  # Format: YYYY-MM-DD
    description: Optional[str] = ""


@router.post("/", status_code=status.HTTP_201_CREATED)
def add_expense(payload: ExpenseCreate, current_user: dict = Depends(get_current_user)):
    doc = {
        "family_id": payload.family_id,
        "user_id": current_user["id"],
        "amount": float(payload.amount),
        "category_id": payload.category_id,
        "visibility": payload.visibility,
        "expense_date": payload.expense_date,
        "description": payload.description,
        "created_at": datetime.now(timezone.utc),
    }
    result = expenses_col.insert_one(doc)
    return {
        "id": str(result.inserted_id),
        "family_id": doc["family_id"],
        "amount": doc["amount"],
        "category_id": doc["category_id"],
        "visibility": doc["visibility"],
        "expense_date": doc["expense_date"],
        "description": doc["description"],
    }


@router.get("/")
def list_expenses(family_id: str, current_user: dict = Depends(get_current_user)):
    items = []
    for e in expenses_col.find({"family_id": family_id}).sort("expense_date", -1):
        items.append({
            "id": str(e["_id"]),
            "family_id": e["family_id"],
            "amount": e["amount"],
            "category_id": e["category_id"],
            "visibility": e["visibility"],
            "expense_date": e["expense_date"],
            "description": e.get("description", ""),
        })
    return items