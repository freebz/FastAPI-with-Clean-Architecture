# 코드 3.27 user/infra/repository/user_repo.py

from fastapi import HTTPException
from utils.db_utils import row_to_dict
--생략--
class UserRepository(IUserRepository):
    --생략--
    def find_by_email(self, email: str) -> User:
        with SessionLocal() as db:
            
            user = db.query(User).filter(User.email == email).first()

        if not user:
            raise HTTPException(status_code=422)
        
        return UserVO(**row_to_dict(user))