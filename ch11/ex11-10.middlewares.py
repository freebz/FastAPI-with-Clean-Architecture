# 코드 11.10 middlewares.py

from fastapi import FastAPI, Request
from common.auth import CurrentUser, decode_access_token
from common.logger import logger
from context_vars import user_context

def create_middlewares(app: FastAPI):
    @app.middleware("http")
    def get_current_user_middleware(request: Request, call_next):
        --생략--
        
        logger.info(request.url)

        response = call_next(request)

        return response