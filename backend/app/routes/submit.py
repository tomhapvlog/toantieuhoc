
from fastapi import APIRouter

router = APIRouter()

@router.post("/submit")
def submit_answers(data: dict):
    return {
        "message": "Feedback từ AI sẽ được xử lý ở đây (placeholder)"
    }
