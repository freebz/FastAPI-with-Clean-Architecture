# 코드 10.5 user/interface/controllers/user_controller.py

from fastapi import BackgroundTasks, APIRouter, Depends

@router.post("", status_code=201, response_model=UserResponse)
def create_user(
    user: CreateUserBody,
    background_tasks: BackgroundTasks,
    --생략--
):
    created_user = user_service.create_user(
        background_tasks=background_tasks,
        --생략--
    )

    return created_user