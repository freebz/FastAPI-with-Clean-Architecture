# 코드 5.2 user/application/user_service.py

def create_user(
        self,
        name: str,
        email: str,
        password: str,
        memo: str | None = None,
    ):
        --생략--
        user: User = User(
            id=self.ulid.generate(),
            name=name,
            email=email,
            password=self.crypto.encrypt(password),
            memo=memo,
            created_at=now,
            updated_at=now,
        )
--생략--