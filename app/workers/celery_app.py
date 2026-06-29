from celery import Celery

celery = Celery(
    "codelens",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
)