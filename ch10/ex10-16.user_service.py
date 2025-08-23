# 코드 10.16 user/application/user_service.py

--생략--
from user.application.send_welcome_email_task import SendWelcomeEmailTask
--생략--

def create_user(
    --생략--
    # background_tasks: BackgroundTasks,
    --생략--
):
    --생략--
    self.user_repo.save(user)

    SendWelcomeEmailTask().run(user.email)
    
    return user