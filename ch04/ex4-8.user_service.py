# 코드 4.8 user/application/user_service.py

class UserService:
    @inject
    def __init__(
        self,
        user_repo: IUserRepository,
    ):