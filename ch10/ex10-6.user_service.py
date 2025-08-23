# 코드 10.6 user/application/user_service.py

from fastapi import BackgroundTasks, status, HTTPException
from user.application.email_service import EmailService
--생략--

class UserService:
    @inject
    def __init__(
        --생략--
        email_service: EmailService,
    ):
        --생략--
        self.email_service = email_service

    def create_user(
        self,
        background_tasks: BackgroundTasks,
        --생략--
    ):
        --생략--
        background_tasks.add_task(
            self.email_service.send_email, user.email
        )
        return user