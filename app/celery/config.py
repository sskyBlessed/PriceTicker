import os

from celery import Celery

REDIS_URL = os.getenv("REDIS_URL")
REDIS_BACK_URL = os.getenv("REDIS_RESULT_BACKEND")

celery_app = Celery(
    "app", broker=REDIS_URL, backend=REDIS_BACK_URL, include=["app.celery.tasks.get_info"]
)

celery_app.conf.beat_schedule = {
    "get-price-info": {"task": "app.celery.tasks.get_info.get_data", "schedule": 60}
}

celery_app.conf.timezone = "UTC"


celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    task_acks_late=True,
    worker_prefetch_multiplier=1,
)
