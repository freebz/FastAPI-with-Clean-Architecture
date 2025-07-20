# 코드 5.9 user/infra/repository/user_repo.py
    
def find_by_id(self, id: str):
    with SessionLocal() as db:
        user = db.query(User).filter(User.id == id).first()

    if not user:
        raise HTTPException(status_code=422)
    
    return UserVO(**row_to_dict(user))

def update(self, user_vo: UserVO):
    with SessionLocal() as db:
        user = db.query(User).filter(User.id == user_vo.id).first()

        if not user:
            raise HTTPException(status_code=422)
        
        user.name = user_vo.name
        user.password = user_vo.password

        db.add(user)
        db.commit()

    return user