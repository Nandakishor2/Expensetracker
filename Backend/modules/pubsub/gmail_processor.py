import base64
import json
import logging
import threading
from pathlib import Path
from typing import Optional

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from modules.gmail_transaction.db_transaction import save_email_transaction
from modules.gmail_transaction.exception import Create_Gmail_Transaction_Error
from modules.gmail_transaction.schema import Create_Gmail_Transaction
from modules.gmail_transaction.task import task_process_email_transaction
from .exception import (
    Gmail_History_Fetch_Exception,
    Gmail_Message_Fetch_Exception,
    Gmail_Payload_Parse_Exception,
    Gmail_Rate_Limit_Exception,
    Gmail_Service_Exception,
    Load_Last_History_ID_Exception,
    Pub_Sub_Dispatch_Exception,
    Pub_Sub_Exception,
    Save_Last_History_ID_Exception,
    Start_History_ID_Expired,
    State_Path_Doesnot_Exists_Exception,
)

_history_lock = threading.Lock()
logger = logging.getLogger("uvicorn")

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
TOKEN_PATH = Path("token.json")
STATE_PATH = Path("history_state.json")

TRANSACTION_KEYWORDS = (
    "debited",
    "credited",
    "upi",
    "transaction",
    "payment",
    "neft",
    "imps",
    "rtgs",
    "invoice",
    "receipt",
    "paid",
    "spent",
)


def get_gmail_service():
    """
    Authenticate and return an authorized Gmail API v1 client.

    Loads the user's OAuth2 credentials from `token.json`, refreshes the
    access token via the saved refresh token if it has expired (persisting
    the updated credentials back to disk), and builds the Gmail service client.
    """
    try:
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
        if creds.expired and creds.refresh_token:
            creds.refresh(Request())
            TOKEN_PATH.write_text(creds.to_json())
        return build("gmail", "v1", credentials=creds)
    except Exception as e:
        logger.exception("Some error occurred while getting Gmail service")
        raise Gmail_Service_Exception(
            details={},
            fe_message="There was some issue while authenticating with Gmail API",
            be_message=f"Error authenticating OAuth account for Gmail service: {e}",
        ) from e


def load_last_history_id() -> Optional[str]:
    """Load the last processed Gmail historyId from STATE_PATH."""
    try:
        if not STATE_PATH.exists():
            raise State_Path_Doesnot_Exists_Exception(
                details={},
                fe_message="Could not find the state path",
                be_message=f"Could not find state path STATE_PATH={STATE_PATH}",
            )
        return json.loads(STATE_PATH.read_text(encoding="utf-8")).get("historyId")
    except State_Path_Doesnot_Exists_Exception:
        raise
    except Exception as e:
        logger.exception("Some error occurred while loading the last history ID")
        raise Load_Last_History_ID_Exception(
            details={},
            fe_message="Some issue occurred while getting last history ID",
            be_message=f"Failed to load last history ID from {STATE_PATH}: {e}",
        ) from e


def save_last_history_id(history_id: str) -> None:
    """Persist the latest processed Gmail historyId to STATE_PATH."""
    try:
        STATE_PATH.write_text(
            json.dumps({"historyId": str(history_id)}), encoding="utf-8"
        )
    except Exception as e:
        logger.exception("Failed to save last history ID %s", history_id)
        raise Save_Last_History_ID_Exception(
            details={},
            fe_message="Failed to save Gmail history checkpoint",
            be_message=f"Error writing historyId={history_id} to {STATE_PATH}: {e}",
        ) from e


def fetch_gmail_history(
    service, start_history_id: str, target_label_id: Optional[str] = None
) -> tuple[list[dict], str]:
    """Fetch paginated Gmail history records starting from start_history_id."""
    try:
        records: list[dict] = []
        page_token: Optional[str] = None
        latest_history_id = str(start_history_id)

        while True:
            params: dict = {
                "userId": "me",
                "startHistoryId": start_history_id,
                "historyTypes": ["messageAdded"],
            }
            if target_label_id:
                params["labelId"] = target_label_id
            if page_token:
                params["pageToken"] = page_token

            history_resp = service.users().history().list(**params).execute()
            records.extend(history_resp.get("history", []))
            if history_resp.get("historyId"):
                latest_history_id = str(history_resp["historyId"])

            page_token = history_resp.get("nextPageToken")
            if not page_token:
                break

        return records, latest_history_id
    except HttpError as err:
        status = getattr(err.resp, "status", None)
        if status == 404:
            logger.warning("startHistoryId %s expired (404)", start_history_id)
            raise Start_History_ID_Expired(
                details={"start_history_id": start_history_id},
                fe_message="Gmail history checkpoint expired",
                be_message=f"Gmail history 404 for startHistoryId={start_history_id}: {err}",
            ) from err
        if status in (403, 429):
            logger.warning("Gmail API rate limit hit during history.list: %s", err)
            raise Gmail_Rate_Limit_Exception(
                details={"status": status},
                fe_message="Gmail API rate limit exceeded",
                be_message=f"Gmail history.list rate limited ({status}): {err}",
            ) from err
        logger.exception("HttpError fetching Gmail history")
        raise Gmail_History_Fetch_Exception(
            details={"status": status},
            fe_message="Failed to fetch Gmail history",
            be_message=f"Gmail history.list HttpError ({status}): {err}",
        ) from err
    except Exception as e:
        logger.exception("Unexpected error fetching Gmail history")
        raise Gmail_History_Fetch_Exception(
            details={},
            fe_message="Failed to fetch Gmail history",
            be_message=f"Unexpected error in fetch_gmail_history: {e}",
        ) from e


def extract_message_ids_from_history(history_records: list[dict]) -> list[str]:
    """Extract deduplicated message IDs in order from Gmail history records."""
    try:
        seen_ids: set[str] = set()
        message_ids: list[str] = []
        for record in history_records:
            for added in record.get("messagesAdded", []):
                msg_id = added.get("message", {}).get("id")
                if msg_id and msg_id not in seen_ids:
                    seen_ids.add(msg_id)
                    message_ids.append(msg_id)
        return message_ids
    except Exception as e:
        logger.exception("Failed to extract message IDs from Gmail history")
        raise Gmail_Payload_Parse_Exception(
            details={},
            fe_message="Failed to parse Gmail history records",
            be_message=f"Error extracting message IDs from history: {e}",
        ) from e


def fetch_gmail_message(service, msg_id: str) -> Optional[dict]:
    """Fetch a full Gmail message by ID; returns None if the message no longer exists (404)."""
    try:
        return (
            service.users()
            .messages()
            .get(userId="me", id=msg_id, format="full")
            .execute()
        )
    except HttpError as err:
        status = getattr(err.resp, "status", None)
        if status == 404:
            logger.warning(
                "Gmail message %s returned 404 (deleted/draft) — skipping", msg_id
            )
            return None
        if status in (403, 429):
            logger.warning("Gmail API rate limit hit fetching message %s: %s", msg_id, err)
            raise Gmail_Rate_Limit_Exception(
                details={"status": status, "msg_id": msg_id},
                fe_message="Gmail API rate limit exceeded",
                be_message=f"Gmail messages.get rate limited ({status}) for {msg_id}: {err}",
            ) from err
        logger.exception("HttpError fetching Gmail message %s", msg_id)
        raise Gmail_Message_Fetch_Exception(
            details={"status": status, "msg_id": msg_id},
            fe_message="Failed to fetch Gmail message",
            be_message=f"Gmail messages.get HttpError ({status}) for {msg_id}: {err}",
        ) from err
    except Exception as e:
        logger.exception("Unexpected error fetching Gmail message %s", msg_id)
        raise Gmail_Message_Fetch_Exception(
            details={"msg_id": msg_id},
            fe_message="Failed to fetch Gmail message",
            be_message=f"Unexpected error fetching message {msg_id}: {e}",
        ) from e


def parse_message_headers(full_msg: dict) -> dict[str, str]:
    """Extract email headers into a name -> value dictionary."""
    try:
        return {
            h["name"]: h["value"]
            for h in full_msg.get("payload", {}).get("headers", [])
            if "name" in h and "value" in h
        }
    except Exception as e:
        logger.exception("Failed to parse headers from Gmail message")
        raise Gmail_Payload_Parse_Exception(
            details={},
            fe_message="Failed to parse Gmail message headers",
            be_message=f"Error parsing Gmail headers: {e}",
        ) from e


def extract_email_body(payload: dict) -> str:
    """Recursively extracts plain text (or fallback body) from a Gmail MIME payload."""
    try:
        if "parts" in payload:
            for part in payload["parts"]:
                if part.get("mimeType") == "text/plain":
                    data = part.get("body", {}).get("data")
                    if data:
                        return base64.urlsafe_b64decode(data).decode(
                            "utf-8", errors="ignore"
                        )
            for part in payload["parts"]:
                text = extract_email_body(part)
                if text:
                    return text

        data = payload.get("body", {}).get("data")
        if data:
            return base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")
        return ""
    except Exception as e:
        logger.exception("Failed to extract plain-text email body")
        raise Gmail_Payload_Parse_Exception(
            details={},
            fe_message="Failed to decode Gmail message body",
            be_message=f"Error in extract_email_body: {e}",
        ) from e


def extract_email_html(payload: dict) -> str:
    """Recursively extracts raw HTML from a Gmail MIME payload, falling back to plain text."""
    try:
        if "parts" in payload:
            for part in payload["parts"]:
                if part.get("mimeType") == "text/html":
                    data = part.get("body", {}).get("data")
                    if data:
                        return base64.urlsafe_b64decode(data).decode(
                            "utf-8", errors="ignore"
                        )
            for part in payload["parts"]:
                html_part = extract_email_html(part)
                if html_part:
                    return html_part

        if payload.get("mimeType") == "text/html":
            data = payload.get("body", {}).get("data")
            if data:
                return base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")

        return extract_email_body(payload)
    except Gmail_Payload_Parse_Exception:
        raise
    except Exception as e:
        logger.exception("Failed to extract HTML email body")
        raise Gmail_Payload_Parse_Exception(
            details={},
            fe_message="Failed to decode Gmail HTML body",
            be_message=f"Error in extract_email_html: {e}",
        ) from e


def is_transaction_email(headers: dict[str, str], snippet: str) -> bool:
    """Check whether the email subject or snippet matches financial transaction keywords."""
    try:
        subject = headers.get("Subject", "").lower()
        combined = f"{subject} {snippet.lower()}"
        return any(kw in combined for kw in TRANSACTION_KEYWORDS)
    except Exception as e:
        logger.exception("Failed to evaluate transaction keywords on email")
        raise Gmail_Payload_Parse_Exception(
            details={},
            fe_message="Failed to classify Gmail message",
            be_message=f"Error in is_transaction_email: {e}",
        ) from e


def build_transaction_payload(
    full_msg: dict, headers: dict[str, str], msg_id: str, fallback_history_id: str
) -> Create_Gmail_Transaction:
    """Build and validate Create_Gmail_Transaction schema from a fetched Gmail message."""
    try:
        snippet = full_msg.get("snippet", "")
        subject = headers.get("Subject") or "(No Subject)"
        sender = headers.get("From") or "Unknown Sender"
        snippet_val = snippet or subject
        html_raw = extract_email_html(full_msg.get("payload", {})) or snippet_val

        return Create_Gmail_Transaction(
            gmail_thread_id=str(full_msg.get("threadId") or msg_id),
            gmail_history_id=str(full_msg.get("historyId") or fallback_history_id),
            gmail_subject=subject,
            gmail_html_raw=html_raw,
            gmail_message_snippet=snippet_val,
            email_sender=sender,
        )
    except Gmail_Payload_Parse_Exception:
        raise
    except Exception as e:
        logger.exception("Failed to build Create_Gmail_Transaction for msg_id=%s", msg_id)
        raise Gmail_Payload_Parse_Exception(
            details={"msg_id": msg_id},
            fe_message="Failed to construct Gmail transaction payload",
            be_message=f"Validation/build error for msg_id={msg_id}: {e}",
        ) from e


def persist_and_queue_email_transaction(payload: Create_Gmail_Transaction) -> None:
    """Persist raw Gmail transaction + outbox record, then enqueue Celery."""
    try:
        result = save_email_transaction(payload)
        task_process_email_transaction.delay(str(result.id))
    except Create_Gmail_Transaction_Error:
        raise
    except Exception as e:
        logger.exception("Failed to dispatch persisted email transaction to Celery")
        raise Pub_Sub_Dispatch_Exception(
            details={},
            fe_message="Failed to queue Gmail transaction for processing",
            be_message=f"Celery/dispatch error after DB persistence: {e}",
        ) from e


def process_gmail_notification(
    new_history_id: str,
    target_label_id: Optional[str] = None,
) -> None:
    """Process a Gmail Pub/Sub history notification with full stage-by-stage error handling."""
    try:
        with _history_lock:
            service = get_gmail_service()
            start_history_id = load_last_history_id()

            if not start_history_id:
                save_last_history_id(new_history_id)
                logger.info("Initialized historyId checkpoint at %s", new_history_id)
                return

            if int(new_history_id) <= int(start_history_id):
                logger.info(
                    "Skipping stale/already-processed historyId=%s (checkpoint=%s)",
                    new_history_id,
                    start_history_id,
                )
                return

            try:
                history_records, latest_id = fetch_gmail_history(
                    service,
                    start_history_id=start_history_id,
                    target_label_id=target_label_id,
                )
            except Start_History_ID_Expired:
                save_last_history_id(new_history_id)
                logger.warning(
                    "Reset expired historyId checkpoint from %s to %s",
                    start_history_id,
                    new_history_id,
                )
                return

            message_ids = extract_message_ids_from_history(history_records)
            for msg_id in message_ids:
                full_msg = fetch_gmail_message(service, msg_id)
                if full_msg is None:
                    continue

                headers = parse_message_headers(full_msg)
                snippet = full_msg.get("snippet", "")

                if not is_transaction_email(headers, snippet):
                    logger.info(
                        "Skipped non-transaction email: %s", headers.get("Subject")
                    )
                    continue

                logger.info(
                    "Transaction Email Captured | From: %s | Subject: %s | Date: %s",
                    headers.get("From") or "Unknown Sender",
                    headers.get("Subject") or "(No Subject)",
                    headers.get("Date"),
                )

                create_transaction_payload : Create_Gmail_Transaction = build_transaction_payload(
                    full_msg=full_msg,
                    headers=headers,
                    msg_id=msg_id,
                    fallback_history_id=new_history_id,
                )
                persist_and_queue_email_transaction(create_transaction_payload)

            save_last_history_id(latest_id)

    except Gmail_Service_Exception as gse:
        logger.error("Gmail authentication/service error: %s", gse.be_message)
        raise

    except State_Path_Doesnot_Exists_Exception as spne:
        logger.error("History state file missing: %s", spne.be_message)
        raise

    except Load_Last_History_ID_Exception as llhe:
        logger.error("Failed loading last history ID: %s", llhe.be_message)
        raise

    except Save_Last_History_ID_Exception as slhe:
        logger.error("Failed saving last history ID: %s", slhe.be_message)
        raise

    except Gmail_Rate_Limit_Exception as grle:
        logger.warning("Gmail API rate limit exceeded: %s", grle.be_message)
        raise

    except Gmail_History_Fetch_Exception as ghfe:
        logger.error("Gmail history fetch error: %s", ghfe.be_message)
        raise

    except Gmail_Message_Fetch_Exception as gmfe:
        logger.error("Gmail message fetch error: %s", gmfe.be_message)
        raise

    except Gmail_Payload_Parse_Exception as gppe:
        logger.error("Gmail payload parse error: %s", gppe.be_message)
        raise

    except Create_Gmail_Transaction_Error as cgte:
        logger.error("Database persistence error: %s", cgte.be_message)
        raise

    except Pub_Sub_Dispatch_Exception as psde:
        logger.error("Celery dispatch error: %s", psde.be_message)
        raise

    except Pub_Sub_Exception as pse:
        logger.error("Pub/Sub domain error: %s", pse.be_message)
        raise

    except Exception as e:
        logger.exception("Unexpected error in process_gmail_notification: %s", e)
        raise Pub_Sub_Exception(
            details={},
            fe_message="Unexpected error processing Gmail notification",
            be_message=f"Unhandled error in process_gmail_notification: {e}",
        ) from e
