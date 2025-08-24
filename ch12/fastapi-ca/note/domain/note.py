# 코드 9.1 note/domain/note.py

from dataclasses import dataclass
from datetime import datetime

@dataclass
class Tag:
    id: str
    name: str
    created_at: datetime
    updated_at: datetime

@dataclass
class Note:
    id: str
    user_id: str
    content: str
    memo_date: str
    tags: list[Tag]
    created_at: datetime
    updated_at: datetime