# 코드 5.10 user/domain/repository/user_repo.py

@abstractmethod
def get_users(self) -> list[User]:
    raise NotImplementedError