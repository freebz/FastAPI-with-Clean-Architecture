# 코드 11.6 context_vars.py

from contextvars import ContextVar

user_context: dict | None = ContextVar("current_user", default=None)