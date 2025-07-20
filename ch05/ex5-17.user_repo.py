# 코드 5.17 user/infra/repository/user_repo.py

def get_users(
        self,
        page: int = 1,
        items_per_page: int = 10,
) -> tuple[int, list[UserVO]]:
    with SessionLocal() as db:
        query = db.query(User)
        total_count = query.count()

        offset = (page - 1) * items_per_page
        users = query.limit(items_per_page).offset(offset).all()

    return total_count, [UserVO(**row_to_dict(user)) for user in users]