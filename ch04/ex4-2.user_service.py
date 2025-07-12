# 코드 4.2 user/application/user_service.py

from typing import Annotated
from fastapi import HTTPException, Depends
--생략--

class UserService:
    def __init__(
        self,
        user_repo: Annotated[IUserRepository, Depends(UserRepository)]
    ):
        self.user_repo = user_repo