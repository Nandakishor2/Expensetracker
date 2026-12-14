import asyncio
import logging
from celery import Celery
from core.settings import settings


celery_app = Celery(
    "email_transaction",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=["modules.gmail_transaction.task"],
)
