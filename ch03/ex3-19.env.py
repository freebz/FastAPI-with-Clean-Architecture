# 코드 3.19 migrations/env.py

from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context
import database
--생략--
target_metadata = database.Base.metadata,
--생략--