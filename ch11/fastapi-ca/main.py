# 코드 11.11 main.py

from example.ch06_02.async_ex import router as async_ex_routers
from example.ch06_02.sync_ex import router as sync_ex_routers
from example.ch08_03.env_ex import router as env_ex_routers
from example.ch10_01.background_task import router as background_task_routers
from example.ch11_01.middleware import create_sample_middleware
from example.ch11_01.context_sample import router as context_ex_router
from containers import Container
from middlewares import create_middlewares
import uvicorn

from fastapi import FastAPI
from user.interface.controllers.user_controller import router as user_routers
from note.interface.controllers.note_controller import router as note_routers
from fastapi.exceptions import RequestValidationError
from fastapi.requests import Request
from fastapi.responses import JSONResponse

container = Container()
container.init_resources()
container.wire(modules=["user.interface.controllers.user_controller"])  

app = FastAPI()
app.container = container

app.include_router(user_routers)
app.include_router(note_routers)
app.include_router(sync_ex_routers)
app.include_router(async_ex_routers)
app.include_router(env_ex_routers)
app.include_router(context_ex_router)
app.include_router(background_task_routers)

create_sample_middleware(app)   # 미들웨어를 등록한다
create_middlewares(app)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=400,
        content=exc.errors(),
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", reload=True)