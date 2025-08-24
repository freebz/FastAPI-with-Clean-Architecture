# 코드 12.6 user/application/user_service.py

class UserService:
    @inject
    def __init__(
        --생략--
        ulid: ULID,
        crypto: Crypto,
        send_welcome_email_task: SendWelcomeEmailTask,
    ):
        --생략--
        self.ulid = ulid
        self.crypto = crypto
        self.send_welcome_email_task = send_welcome_email_task

    def create_user(
        --생략--
    ):
        --생략--
        self.send_welcome_email_task.delay(user.email)
        
        return user