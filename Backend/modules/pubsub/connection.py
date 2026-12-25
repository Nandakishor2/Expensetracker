import json
import logging
from typing import Any

from google.cloud import pubsub_v1
from google.cloud.pubsub_v1.subscriber.futures import StreamingPullFuture
from google.oauth2 import service_account

from core.settings import settings
from exceptions.base import Base_Application_Exception
from modules.pubsub.gmail_processor import process_gmail_notification
from .exception import (
    Pub_Sub_Exception,
    Pub_Sub_Response_Exception,
    Pub_Sub_Service_Exception,
)

logger = logging.getLogger("uvicorn")


def parse_pubsub_payload(message: pubsub_v1.subscriber.message.Message) -> dict[str, Any]:
    """Decode and parse the JSON payload from a Pub/Sub message."""
    try:
        decoded = message.data.decode("utf-8")
        payload = json.loads(decoded)
        if not isinstance(payload, dict):
            raise ValueError(f"Expected JSON object payload, got {type(payload).__name__}")
        return payload
    except Exception as e:
        logger.exception("Invalid Pub/Sub message payload")
        raise Pub_Sub_Response_Exception(
            details={},
            fe_message="Invalid Pub/Sub notification payload",
            be_message=f"Failed to parse Pub/Sub message payload: {e}",
        ) from e


def load_pubsub_credentials() -> service_account.Credentials:
    """Load Google Cloud service account credentials for Pub/Sub."""
    try:
        return service_account.Credentials.from_service_account_file(
            settings.SERVICE_ACCOUNT
        )
    except Exception as e:
        logger.exception("Failed to load Pub/Sub service account credentials")
        raise Pub_Sub_Service_Exception(
            details={},
            fe_message="Unable to authenticate Pub/Sub service account",
            be_message=f"Failed loading service account file '{settings.SERVICE_ACCOUNT}': {e}",
        ) from e


def pubsub_callback(message: pubsub_v1.subscriber.message.Message) -> None:
    """Handle an incoming Google Pub/Sub message with explicit domain error handling."""
    try:
        payload = parse_pubsub_payload(message)
        logger.info("Received Pub/Sub payload: %s", payload)

        if "historyId" in payload:
            process_gmail_notification(str(payload["historyId"]))

        message.ack()
    except Pub_Sub_Response_Exception as pre:
        logger.error("Malformed Pub/Sub payload [%s]: %s", pre.error_type.value, pre.be_message)
        message.nack()
    except Pub_Sub_Exception as pse:
        logger.error(
            "Pub/Sub processing error [%s]: %s | %s",
            pse.error_type.value,
            pse.fe_message,
            pse.be_message,
        )
        message.nack()
    except Base_Application_Exception as bae:
        logger.error(
            "Application error in Pub/Sub callback [%s]: %s | %s",
            bae.error_type.value,
            bae.fe_message,
            bae.be_message,
        )
        message.nack()
    except Exception as exc:
        logger.error("Unexpected error processing Pub/Sub message: %s", exc, exc_info=True)
        message.nack()


def connect_pubsub() -> tuple[pubsub_v1.SubscriberClient, StreamingPullFuture]:
    """Initialize Pub/Sub subscriber and start listening for Gmail notifications."""
    logger.info("Connecting to Google Pub/Sub...")

    try:
        credentials = load_pubsub_credentials()
        subscriber = pubsub_v1.SubscriberClient(credentials=credentials)
        subscription_path = subscriber.subscription_path(
            settings.PROJECT_ID, settings.SUBSCRIPTION_ID
        )

        streaming_pull_future = subscriber.subscribe(
            subscription_path,
            callback=pubsub_callback,
            flow_control=pubsub_v1.types.FlowControl(max_messages=1),
        )
        logger.info("Connected and listening on %s", subscription_path)
        return subscriber, streaming_pull_future
    except Pub_Sub_Service_Exception:
        raise
    except Exception as e:
        logger.exception("Failed to connect to Google Pub/Sub")
        raise Pub_Sub_Service_Exception(
            details={},
            fe_message="Unable to connect to Google Pub/Sub",
            be_message=f"Pub/Sub subscriber initialization failed: {e}",
        ) from e


def disconnect_pubsub(
    subscriber: pubsub_v1.SubscriberClient,
    streaming_pull_future: StreamingPullFuture,
) -> None:
    """Gracefully cancel the Pub/Sub pull future and close the subscriber client."""
    logger.info("Closing Google Pub/Sub connection...")
    try:
        streaming_pull_future.cancel()
        try:
            streaming_pull_future.result(timeout=5)
        except Exception:
            pass
        subscriber.close()
        logger.info("Google Pub/Sub connection closed.")
    except Exception:
        logger.exception("Error while closing Google Pub/Sub connection")
