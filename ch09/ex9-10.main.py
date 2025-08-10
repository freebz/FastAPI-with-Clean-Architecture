# 코드 9.10 main.py

from user.interface.controllers.user_controller import router as user_routers
from note.interface.controllers.note_controller import router as note_routers

app = FastAPI()
app.container = container

app.include_router(user_routers)
app.include_router(note_routers)

--생략--