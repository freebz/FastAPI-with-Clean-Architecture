# 코드 3.2 Profile을 별도 클래스로 분리한 도메인

from dataclasses import dataclass
from datetime import datetime

@dataclass
class Profile:
    name: str
    email: str

@dataclass
class User:
    id: str
    profile: Profile
    password: str
    created_at: datetime
    updated_at: datetime