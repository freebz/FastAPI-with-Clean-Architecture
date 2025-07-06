# 코드 1.2 main.py에서 서버를 구동시키기

import uvicorn

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"Hello": "FastAPI"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", reload=True)