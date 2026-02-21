
from fastapi import APIRouter
import uuid

router = APIRouter()

fake_users = {}

@router.post("/login")
def login(data: dict):
    name = data["name"]
    grade = data["grade"]

    if name not in fake_users:
        user_id = str(uuid.uuid4())
        fake_users[name] = {"user_id": user_id, "grade": grade, "current_index": 0}
    return fake_users[name]
