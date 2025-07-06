# 코드 3.11 user/interface/controllers/user_controller.py

from fastapi import APIRouter

router = APIRouter(prefix="/users")

@router.post("", status_code=201)
def create_user():
    return "user created"