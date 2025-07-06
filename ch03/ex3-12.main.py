# 코드 3.12 main.py

--생략--
from user.interface.controllers.user_controller import router as user_routers

app = FastAPI()
app.include_router(user_routers)
--생략--