# 코드 4.1 user/interface/controllers/user_controller.py

from typing import Annotated
from fastapi import APIRouter, Depends
--생략--

@router.post("", status_code=201)
def create_user(
    user: CreateUserBody,
    user_service: Annotated[UserService, Depends(UserService)]
):
    created_user = user_service.create_user(
        name=user.name,
        email=user.email,
        password=user.password
    )