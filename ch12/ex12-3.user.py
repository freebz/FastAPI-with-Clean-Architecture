# 코드 12.3 유저 도메인에서 UserCreatedEvent를 발송하는 경우

from typing import Self
from user.domain.user import User as UserVO

class User:
    def create(self, dto: UserVO) -> Self:
        user = User(
            --생략--
        )

        user_created_event = UserCreatedEvent(user)
        send_event(user_created_event)

        return user