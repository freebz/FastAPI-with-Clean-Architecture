# 코드 5.6 user/domain/repository/user_repo.py
 
@abstractmethod
def find_by_id(self, id: str) -> User:
    raise NotImplementedError

@abstractmethod
def update(self, user: User):
    raise NotImplementedError