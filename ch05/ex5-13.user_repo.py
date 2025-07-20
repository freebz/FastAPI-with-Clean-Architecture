# 코드 5.13 user/infra/repository/user_repo.py

def get_users(self) -> list[UserVO]:
    with SessionLocal() as db:
        users = db.query(User).all()

    return [UserVO(**row_to_dict(user)) for user in users]