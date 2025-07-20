# 코드 5.15 user/application/user_service.py
    
def get_users(self, page: int, items_per_page: int) -> tuple[int, list[User]]:
    users = self.user_repo.get_users(page, items_per_page)

    return users