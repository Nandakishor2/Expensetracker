import json
import logging
from pathlib import Path

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from core.settings import settings
from .exception import (
    Gmail_Service_Exception,
    Pub_Sub_Exception,
    Save_Last_History_ID_Exception,
)

logger = logging.getLogger(__name__)

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
TOKEN_PATH = Path("token.json")
STATE_PATH = Path("history_state.json")


def authorize_gmail_client() -> Credentials:
    """Run OAuth local server flow and save token.json."""
    try:
        flow = InstalledAppFlow.from_client_secrets_file(settings.KEY_PATH, SCOPES)
        creds = flow.run_local_server(port=0)
        TOKEN_PATH.write_text(creds.to_json(), encoding="utf-8")
        return creds
    except Exception as e:
        logger.exception("Failed to authorize Gmail OAuth client")
        raise Gmail_Service_Exception(
            details={},
            fe_message="Failed to authorize Gmail account",
            be_message=f"OAuth authorization flow failed using '{settings.KEY_PATH}': {e}",
        ) from e


def build_gmail_client(creds: Credentials):
    """Build an authenticated Gmail v1 service client."""
    try:
        return build("gmail", "v1", credentials=creds)
    except Exception as e:
        logger.exception("Failed to build Gmail service client")
        raise Gmail_Service_Exception(
            details={},
            fe_message="Failed to build Gmail API client",
            be_message=f"Error constructing Gmail service client: {e}",
        ) from e


def list_gmail_labels(service) -> list[dict]:
    """Fetch available Gmail labels for the authenticated user."""
    try:
        return service.users().labels().list(userId="me").execute().get("labels", [])
    except HttpError as err:
        logger.exception("HttpError listing Gmail labels")
        raise Gmail_Service_Exception(
            details={"status": getattr(err.resp, "status", None)},
            fe_message="Failed to list Gmail labels",
            be_message=f"Gmail labels.list HttpError: {err}",
        ) from err
    except Exception as e:
        logger.exception("Unexpected error listing Gmail labels")
        raise Gmail_Service_Exception(
            details={},
            fe_message="Failed to list Gmail labels",
            be_message=f"Error listing Gmail labels: {e}",
        ) from e


def register_gmail_watch(service, topic_name: str, label_ids: list[str]) -> dict:
    """Register Gmail push notifications on the configured Pub/Sub topic."""
    try:
        watch_body = {
            "labelIds": label_ids,
            "topicName": topic_name,
        }
        return service.users().watch(userId="me", body=watch_body).execute()
    except HttpError as err:
        logger.exception("HttpError registering Gmail watch")
        raise Pub_Sub_Exception(
            details={"status": getattr(err.resp, "status", None)},
            fe_message="Failed to register Gmail Pub/Sub watch",
            be_message=f"Gmail users.watch HttpError: {err}",
        ) from err
    except Exception as e:
        logger.exception("Unexpected error registering Gmail watch")
        raise Pub_Sub_Exception(
            details={},
            fe_message="Failed to register Gmail Pub/Sub watch",
            be_message=f"Error registering Gmail watch: {e}",
        ) from e


def save_watch_history_state(history_id: str) -> None:
    """Persist the initial Gmail watch historyId to history_state.json."""
    try:
        STATE_PATH.write_text(
            json.dumps({"historyId": str(history_id)}), encoding="utf-8"
        )
    except Exception as e:
        logger.exception("Failed to save watch historyId=%s", history_id)
        raise Save_Last_History_ID_Exception(
            details={},
            fe_message="Failed to save initial Gmail history checkpoint",
            be_message=f"Error writing historyId={history_id} to {STATE_PATH}: {e}",
        ) from e


def run_watch_registration() -> dict:
    """Authorize Gmail, register Pub/Sub watch, and persist initial historyId."""
    try:
        creds = authorize_gmail_client()
        service = build_gmail_client(creds)
        labels = list_gmail_labels(service)
        for lbl in labels:
            if lbl.get("name", "").lower() == "transactions":
                logger.info("Found Transactions Label ID: %s", lbl.get("id"))

        topic_name = f"projects/{settings.PROJECT_ID}/topics/expense_tracker"
        res = register_gmail_watch(service, topic_name=topic_name, label_ids=["INBOX"])
        save_watch_history_state(str(res["historyId"]))
        logger.info("Gmail watch registered: %s", res)
        return res
    except Gmail_Service_Exception:
        raise
    except Save_Last_History_ID_Exception:
        raise
    except Pub_Sub_Exception:
        raise
    except Exception as e:
        logger.exception("Unexpected error during watch registration")
        raise Pub_Sub_Exception(
            details={},
            fe_message="Failed to complete Gmail watch setup",
            be_message=f"Unhandled error in run_watch_registration: {e}",
        ) from e


if __name__ == "__main__":
    run_watch_registration()
