# 코드 10.13 example/ch10_02/celery_result.py

from celery.result import AsyncResult
from common.messaging import celery

if __name__ == "__main__":
    async_result = AsyncResult("87d02ecc-e15e-4769-9cd5-b02283c3506f", app=celery)
    result = async_result.result

    print(result)