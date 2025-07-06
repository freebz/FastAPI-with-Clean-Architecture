# 코드 3.24 try-finally로 항상 세션을 닫도록 보장한다.

--생략--
class UserRepository(IUserRepository):
--생략--
    def save(self, user: UserVO):
        --생략--
        with SessionLocal() as db:
            try:
                db = SessionLocal()
                db.add(new_user)
                db.commit()
            finally:
                db.close()