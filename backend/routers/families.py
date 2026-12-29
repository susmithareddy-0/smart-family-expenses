import secrets
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, status
from pydantic import BaseModel

from backend.database import families_col, family_members_col
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/families", tags=["Families"])


class FamilyCreate(BaseModel):
    name: str


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_family(payload: FamilyCreate, current_user: dict = Depends(get_current_user)):
    join_code = secrets.token_hex(3).upper()
    family_doc = {
        "name": payload.name,
        "join_code": join_code,
        "created_by": current_user["id"],
        "created_at": datetime.now(timezone.utc),
    }
    result = families_col.insert_one(family_doc)
    family_id = str(result.inserted_id)

    family_members_col.insert_one({
        "family_id": family_id,
        "user_id": current_user["id"],
        "role": "admin",
        "joined_at": datetime.now(timezone.utc),
    })

    return {
        "id": family_id,
        "name": family_doc["name"],
        "join_code": join_code,
    }


@router.get("/")
def list_my_families(current_user: dict = Depends(get_current_user)):
    memberships = list(family_members_col.find({"user_id": current_user["id"]}))
    family_ids = {m["family_id"] for m in memberships}
    results = []
    for f in families_col.find({}):
        if str(f["_id"]) in family_ids:
            results.append({
                "id": str(f["_id"]),
                "name": f["name"],
                "join_code": f["join_code"],
            })
    return results