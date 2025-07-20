# 코드 5.19 user/application/user_service.py
    
def delete_user(self, user_id: str):
    self.user_repo.delete(user_id)