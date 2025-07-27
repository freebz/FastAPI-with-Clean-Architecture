# 코드 7.3 user/application/user_service.py

from fastapi import status
from common.auth import create_access_token
--생략--

def login(self, email: str, password: str):
    user = self.user_repo.find_by_email(email)

    if not self.crypto.verify(password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    
    access_token = create_access_token(
        payload={"user_id": user.id}
    )

    return access_token