# 코드 4.5 user/application/user_service.py

from dependency_injector.wiring import inject, Provide
from fastapi import Depends
from containers import Container
--생략--

class UserService:
    @inject
    def __init__(
        self,
        user_repo: IUserRepository = Depends(
            Provide[Container.user_repo]
        )
    ):
        self.user_repo = user_repo