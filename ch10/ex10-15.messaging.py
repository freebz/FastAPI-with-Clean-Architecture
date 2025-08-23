# 코드 10.15 common/messaging.py

from user.application.send_welcome_email_task import SendWelcomeEmailTask

settings = get_settings()
--생략--
celery.register_task(SendWelcomeEmailTask())