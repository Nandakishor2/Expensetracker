import asyncio
import json
import logging
from typing import Optional

from google.cloud import pubsub_v1
from google.cloud.pubsub_v1.subscriber.futures import StreamingPullFuture
from google.oauth2 import service_account

from core.settings import settings
from modules.pubsub.gmail_processor import process_gmail_notification

logger = logging.getLogger("uvicorn")

_main_loop: Optional[asyncio.AbstractEventLoop] = None


def pubsub_callback(message: pubsub_v1.subscriber.message.Message) -> None:
    try:
        payload = json.loads(message.data.decode("utf-8"))
        logger.info("Received Pub/Sub payload: %s", payload)

        if "historyId" in payload:
            process_gmail_notification(str(payload["historyId"]), loop=_main_loop)

        message.ack()
    except Exception as exc:
        logger.error("Error processing Pub/Sub message: %s", exc, exc_info=True)
        message.nack()


def connect_pubsub() -> tuple[pubsub_v1.SubscriberClient, StreamingPullFuture]:
    global _main_loop
    logger.info("Connecting to Google Pub/Sub...")

    try:
        _main_loop = asyncio.get_running_loop()
    except RuntimeError:
        _main_loop = None

    credentials = service_account.Credentials.from_service_account_file(
        settings.SERVICE_ACCOUNT
    )
    subscriber = pubsub_v1.SubscriberClient(credentials=credentials)
    subscription_path = subscriber.subscription_path(
        settings.PROJECT_ID, settings.SUBSCRIPTION_ID
    )

    streaming_pull_future = subscriber.subscribe(
        subscription_path, callback=pubsub_callback
    )
    logger.info("Connected and listening on %s", subscription_path)

    return subscriber, streaming_pull_future


def disconnect_pubsub(
    subscriber: pubsub_v1.SubscriberClient,
    streaming_pull_future: StreamingPullFuture,
) -> None:
    global _main_loop
    logger.info("Closing Google Pub/Sub connection...")
    streaming_pull_future.cancel()
    try:
        streaming_pull_future.result(timeout=5)
    except Exception:
        pass
    subscriber.close()
    _main_loop = None
    logger.info("Google Pub/Sub connection closed.")
