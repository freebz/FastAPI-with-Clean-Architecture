# 코드 10.11 config.py

class Settings(BaseSettings):
    --생략--
    celery_broker_url: str
    celery_backend_url: str