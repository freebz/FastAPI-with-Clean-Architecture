# 코드 5.26 user/interface/controllers/user_controller.py

class GetUsersResponse(BaseModel):
    total_count: int
    page: int
    users: list[UserResponse]

@router.get("")
@inject
def get_users(생략) -> GetUsersResponse:
    --생략--