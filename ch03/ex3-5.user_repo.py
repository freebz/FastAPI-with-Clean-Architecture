# 코드 3.5 user/domain/repository/user_repo.py

from abc import ABCMeta
from user.domain.user import User

class IUserRepository(metaclass=ABCMeta):
    @abstractmethod
    def save(self, user: User):
        raise NotImplementedError