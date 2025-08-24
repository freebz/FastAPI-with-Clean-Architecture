# 코드 12.5 containers.py

from ulid import ULID
from utils.crypto import Crypto
from user.application.send_welcome_email_task import SendWelcomeEmailTask
--생략--

class Container(containers.DeclarativeContainer):
    --생략--
    ulid = providers.Factory(ULID)
    crypto = providers.Factory(Crypto)
    send_welcome_email_task = providers.Factory(SendWelcomeEmailTask)

    user_service = providers.Factory(
        UserService,
        --생략--
        ulid=ulid,
        crypto=crypto,
        send_welcome_email_task=send_welcome_email_task
    )