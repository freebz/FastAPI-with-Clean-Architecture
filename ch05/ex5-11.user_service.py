# 코드 5.11 user/application/user_service.py
    
def get_users(self) -> list[User]:
    return self.user_repo.get_users()