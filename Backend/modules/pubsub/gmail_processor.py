import asyncio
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

from connections.postgres import AsyncSessionLocal
from modules.gmail_transaction.db_transaction import create_email_transaction
from modules.gmail_transaction.schema import Create_Gmail_Transaction

from modules.gmail_transaction.task import task_process_email_transaction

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
    creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN_PATH.write_text(creds.to_json())
    return build("gmail", "v1", credentials=creds)


def load_last_history_id() -> str | None:
    if not STATE_PATH.exists():
        return None
    return json.loads(STATE_PATH.read_text()).get("historyId")


def save_last_history_id(history_id: str) -> None:
    STATE_PATH.write_text(json.dumps({"historyId": str(history_id)}))


def extract_email_body(payload: dict) -> str:
    """Recursively extracts plain text (or fallback body) from a Gmail MIME payload."""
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


def extract_email_html(payload: dict) -> str:
    """Recursively extracts raw HTML from a Gmail MIME payload, falling back to plain text."""
    if "parts" in payload:
        for part in payload["parts"]:
            if part.get("mimeType") == "text/html":
                data = part.get("body", {}).get("data")
                if data:
                    return base64.urlsafe_b64decode(data).decode(
                        "utf-8", errors="ignore"
                    )
        for part in payload["parts"]:
            html = extract_email_html(part)
            if html:
                return html

    if payload.get("mimeType") == "text/html":
        data = payload.get("body", {}).get("data")
        if data:
            return base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")

    return extract_email_body(payload)


def is_transaction_email(headers: dict, snippet: str) -> bool:
    subject = headers.get("Subject", "").lower()
    combined = f"{subject} {snippet.lower()}"
    return any(kw in combined for kw in TRANSACTION_KEYWORDS)


async def _persist_email_transaction(payload: Create_Gmail_Transaction) -> None:
    async with AsyncSessionLocal() as db:
        result = await create_email_transaction(payload, db)
    
    task_process_email_transaction.delay(str(result.id))



def _dispatch_persist(
    payload: Create_Gmail_Transaction,
    loop: Optional[asyncio.AbstractEventLoop] = None,
) -> None:
    if loop is not None and loop.is_running():
        future = asyncio.run_coroutine_threadsafe(
            _persist_email_transaction(payload), loop
        )
        future.result()
    else:
        asyncio.run(_persist_email_transaction(payload))


def process_gmail_notification(
    new_history_id: str,
    target_label_id: str | None = None,
    loop: Optional[asyncio.AbstractEventLoop] = None,
) -> None:
    with _history_lock:
        service = get_gmail_service()
        start_history_id = load_last_history_id()

        if not start_history_id:
            save_last_history_id(new_history_id)
            logger.info("Initialized historyId checkpoint at %s", new_history_id)
            return

        try:
            history_req = (
                service.users()
                .history()
                .list(
                    userId="me",
                    startHistoryId=start_history_id,
                    historyTypes=["messageAdded"],
                    **({"labelId": target_label_id} if target_label_id else {}),
                )
            )
            history_resp = history_req.execute()
        except HttpError as err:
            if err.resp.status == 404:
                logger.warning("startHistoryId expired (404); resetting to latest ID.")
                save_last_history_id(new_history_id)
                return
            raise

        seen_ids = set()
        for record in history_resp.get("history", []):
            for added in record.get("messagesAdded", []):
                msg = added["message"]
                msg_id = msg["id"]
                if msg_id in seen_ids:
                    continue
                seen_ids.add(msg_id)

                full_msg = (
                    service.users()
                    .messages()
                    .get(userId="me", id=msg_id, format="full")
                    .execute()
                )
                headers = {
                    h["name"]: h["value"]
                    for h in full_msg.get("payload", {}).get("headers", [])
                }
                snippet = full_msg.get("snippet", "")

                if not is_transaction_email(headers, snippet):
                    logger.info(
                        "Skipped non-transaction email: %s", headers.get("Subject")
                    )
                    continue

                subject = headers.get("Subject") or "(No Subject)"
                sender = headers.get("From") or "Unknown Sender"
                snippet_val = snippet or subject
                html_raw = (
                    extract_email_html(full_msg.get("payload", {})) or snippet_val
                )

                logger.info(
                    "Transaction Email Captured | From: %s | Subject: %s | Date: %s",
                    sender,
                    subject,
                    headers.get("Date"),
                )

                create_transaction_payload = Create_Gmail_Transaction(
                    gmail_thread_id=str(full_msg.get("threadId") or msg_id),
                    gmail_history_id=str(full_msg.get("historyId") or new_history_id),
                    gmail_subject=subject,
                    gmail_html_raw=html_raw,
                    gmail_message_snippet=snippet_val,
                    email_sender=sender,
                )

                _dispatch_persist(create_transaction_payload, loop=loop)

        latest_id = str(history_resp.get("historyId", new_history_id))
        save_last_history_id(latest_id)
