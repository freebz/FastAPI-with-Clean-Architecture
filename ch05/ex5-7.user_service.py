# 코드 5.7 user/application/user_service.py

def update_user(
    self,
    user_id: str,
    name: str | None = None,
    password: str | None = None,
):
    user = self.user_repo.find_by_id(user_id)

    if name:
        user.name = name
    if password:
        user.password = self.crypto.encrypt(password)
    user.updated_at = datetime.now()

    self.user_repo.update(user)

    return user