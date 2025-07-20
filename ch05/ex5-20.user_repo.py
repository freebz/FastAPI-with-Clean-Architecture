# 코드 5.17 user/infra/repository/user_repo.py
    
def delete(self, id: str):
    with SessionLocal() as db:
        user = db.query(User).filter(User.id == id).first()

        if not user:
            raise HTTPException(status_code=422)
        
        db.delete(user)
        db.commit()