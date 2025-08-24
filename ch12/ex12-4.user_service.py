# 코드 12.4 user/application/user_service.py

def create_user(
    self,
    name: str,
    email: str,
    password: str,
    memo: str | None = None,
):
    _user = None
    try:
        _user = self.user_repo.find_by_email(email)
    except HTTPException as e:
        if e.status_code != 422:
            raise e
        
    if _user:
        raise HTTPException(status_code=422)
    
    now = datetime.now()
    user: User = User(
        id=self.ulid.generate(),
        name=name,
        email=email,
        password=self.crypto.encrypt(password),
        memo=memo,
        created_at=now,
        updated_at=now,
    )
    self.user_repo.save(user)

    SendWelcomeEmailTask().run(user.email)
    
    return user