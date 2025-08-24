# 코드 10.8 example/ch10_02/celery_task.py

from common.messaging import celery

@celery.task
def add(x, y):
    return x + y