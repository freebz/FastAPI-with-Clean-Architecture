# 코드 5.1 user/domain/user.py

class User:
    id: str
    name: str
    email: str
    password: str
    memo: str | None
    created_at: datetime
    updated_at: datetime