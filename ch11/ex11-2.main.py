# 코드 11.2 main.py

--생략--
from example.ch11_01.middleware import create_sample_middleware

app = FastAPI()
app.container = container

--생략--

create_sample_middleware(app)
--생략--