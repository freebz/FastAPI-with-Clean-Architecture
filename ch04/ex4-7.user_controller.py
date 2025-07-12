# 코드 4.7 user/interface/controllers/user_controller.py

from dependency_injector.wiring import inject, Provide
from containers import Container
--생략--

@router.post("", status_code=201)
@inject
def create_user(
    user: CreateUserBody,
    user_service: UserService = Depends(Provide[Container.user_service]),
    # user_service: UserService = Depends(Provide["user_service"]),
):