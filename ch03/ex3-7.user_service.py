# 코드 3.7 user/application/user_service.py

--생략--
from fastapi import HTTPException
--생략--
class UserService:
    def __init__(self):
        --생략--

    def create_user(self, name: str, email: str, password: str):
        _user = None

        try:
            _user = self.user_repo.find_by_email(email)
        except HTTPException as e:
            if e.status_code != 422:
                raise e
            
        if _user:
            raise HTTPException(status_code=422)
        
        now = datetime.now()
        user: User = User(
            --생략--
        )
        self.user_repo.save(user)

        return user