# 코드 6.4 main.py

from example.ch06_02.async_ex import router as async_ex_routers
--생략--
app = FastAPI()
--생략--
app.include_router(async_ex_routers)
--생략--