from celery import Celery
from app.core.config import setting


celery_app = Celery("worker", broker=setting.CELERY_BROKER_URL, backend=setting.CELERY_RESULT_BACKEND)


celery_app.conf.update(
    # broker_use_ssl=ssl_options,
    # redis_backend_use_ssl=ssl_options,
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    enable_utc=True,
    timezone='Europe/Moscow',
    broker_connection_retry_on_startup=True,
    # task_acks_late=True,
    # task_reject_on_worker_lost=True,
)

import app.task  # noqa: E402 — после celery_app, иначе циклический импорт