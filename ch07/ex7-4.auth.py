# 코드 7.4 common/auth.py

from enum import StrEnum
--생략--
    
class Role(StrEnum):
    ADMIN = "ADMIN"
    USER = "USER"