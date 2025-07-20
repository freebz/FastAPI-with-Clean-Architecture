# 코드 5.14 user/domain/repository/user_repo.py

@abstractmethod
def get_users(self, page: int, items_per_page: int)
    -> tuple[int, list[User]]:
    raise NotImplementedError