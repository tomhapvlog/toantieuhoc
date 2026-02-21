
from fastapi import APIRouter

router = APIRouter()

fake_questions = [
    {"question_text": "Lan có 5 quả táo, mẹ cho thêm 3 quả. Hỏi Lan có bao nhiêu quả táo?"},
    {"question_text": "Có 10 viên kẹo, ăn 4 viên. Còn lại bao nhiêu?"},
    {"question_text": "Có 7 con mèo và 6 con chó. Tổng bao nhiêu con?"},
    {"question_text": "Minh có 12 bút, cho bạn 5 bút. Còn bao nhiêu?"},
    {"question_text": "Có 9 quyển sách, mua thêm 8 quyển. Tổng bao nhiêu?"}
]

@router.get("/questions/{user_id}")
def get_questions(user_id: str):
    return fake_questions
