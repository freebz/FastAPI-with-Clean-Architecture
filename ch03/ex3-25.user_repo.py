# 코드 3.25 user/infra/repository/user_repo.py

def find_by_email(self, email: str) -> User:
    with SessionLocal() as db:
        user = db.query(User).filter(User.email == email).first()

    if not user:
        raise HTTPException(status_code=422)
    
    return UserVO(
        id=user.id,
        name=user.name,
        email=user.email,
        password=user.password,
        created_at=user.created_at,
        updated_at=user.updated_at,
    )