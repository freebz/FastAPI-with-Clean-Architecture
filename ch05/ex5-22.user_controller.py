# 코드 5.22 user/interface/controllers/user_controller.py

class CreateUserBody(BaseModel):
    name: str
    email: str
    password: str

@router.post("", status_code=201, response_model=UserResponse)
@inject
def create_user(
    user: CreateUserBody,
    user_service: UserService = Depends(Provide[Container.user_service]),
):
    --생략--