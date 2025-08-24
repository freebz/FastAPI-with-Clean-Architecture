# 코드 11.4 main.py

--생략--
from example.ch11_01.middleware import create_sample_middleware
from example.ch11_01.context_sample import router as context_ex_router

app = FastAPI()
app.container = Container()

--생략--
app.include_router(env_ex_routers)
app.include_router(context_ex_router)

--생략--