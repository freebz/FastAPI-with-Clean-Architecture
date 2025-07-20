# 코드 5.23 user/interface/controllers/user_controller.py

from pydantic import BaseModel, EmailStr, Field
--생략--

class CreateUserBody(BaseModel):
    name: str = Field(min_length=2, max_length=32)
    email: EmailStr = Field(max_length=64)
    password: str = Field(min_length=8, max_length=32)

@router.post("", status_code=201)
def create_user(
    user: CreateUserBody,
    user_service: UserService = Depends(Provide[Container.user_service]),
):
    --생략--