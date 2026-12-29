from pydantic import BaseModel, EmailStr
from decimal import Decimal
from datetime import date
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    is_earning: bool = False

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_earning: bool
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class FamilyCreate(BaseModel):
    name: str

class FamilyJoin(BaseModel):
    join_code: str

class ExpenseCreate(BaseModel):
    family_id: int
    amount: Decimal
    category_id: int
    expense_date: date
    visibility: str = "private"  # "shared" or "private"
    description: Optional[str] = None

class ExpenseOut(BaseModel):
    id: int
    user_id: int
    family_id: int
    amount: Decimal
    category_id: int
    expense_date: date
    visibility: str
    description: Optional[str]
    class Config:
        from_attributes = True