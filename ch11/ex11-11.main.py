# 코드 11.11 main.py

from containers import Container
from middlewares import create_middlewares
--생략--
app = FastAPI()
app.container = Container()

--생략--
create_sample_middleware(app)   # 미들웨어를 등록한다
create_middlewares(app)