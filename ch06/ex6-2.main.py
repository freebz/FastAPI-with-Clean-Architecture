# 코드 6.2 main.py

from example.ch06_02.sync_ex import router as sync_ex_routers
--생략--
app = FastAPI()
--생략--
app.include_router(sync_ex_routers)
--생략--