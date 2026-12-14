import asyncio
import html
import re
import time
import uuid

from celery.utils.log import get_task_logger

from connections.celery import celery_app
from connections.postgres import StandaloneAsyncSessionLocal, close_database
from core.settings import settings
from modules.ollama_qwen3_4b_instruct.exception import (
    Ollama_Connection_Exception,
    Ollama_Response_Exception,
)
from modules.ollama_qwen3_4b_instruct.service import process_with_qwen
from .exception import Task_Gmail_Processing_Error
from .repository import (
    Gmail_Outbox_Transaction_Repository,
    Gmail_Transaction_Repository,
)
from .schema import OutboxProcessStatus

logger = get_task_logger(__name__)

_BODY_RE = re.compile(r"<body\b[^>]*>(.*?)</body>", re.IGNORECASE | re.DOTALL)
_NOISE_TAGS_RE = re.compile(
    r"<(script|style|head)\b[^>]*>.*?</\1>|<!--.*?-->",
    re.IGNORECASE | re.DOTALL,
)
_HTML_TAG_RE = re.compile(r"<[^>]+>")


def _clean_email_html(raw_html: str) -> str:
    """Extract clean readable text from raw email HTML using stdlib only."""
    body_match = _BODY_RE.search(raw_html)
    content = body_match.group(1) if body_match else raw_html
    content = _NOISE_TAGS_RE.sub(" ", content)
    content = _HTML_TAG_RE.sub(" ", content)
    return " ".join(html.unescape(content).split())


def _set_task_state(task, state: str, **meta) -> None:
    """Update Celery task state in the result backend when running with a task ID."""
    if task is not None and getattr(task.request, "id", None):
        task.update_state(state=state, meta=meta)


async def _update_outbox_status(
    outbox_uuid: uuid.UUID, status: OutboxProcessStatus
) -> None:
    try:
        async with StandaloneAsyncSessionLocal() as db:
            outbox_repo = Gmail_Outbox_Transaction_Repository(db=db)
            await outbox_repo.update_outbox_transaction_status(outbox_uuid, status)
        logger.info("Outbox %s status updated to %s", outbox_uuid, status.value)
    except Exception:
        logger.exception(
            "Failed to update outbox status for %s to %s", outbox_uuid, status.value
        )


async def _process_email_transaction(outbox_uuid: uuid.UUID, task=None) -> dict:
    try:
        logger.info("[1/5] Starting processing for outbox_id=%s", outbox_uuid)
        _set_task_state(
            task,
            "FETCHING_OUTBOX",
            step="fetching_outbox",
            outbox_id=str(outbox_uuid),
        )

        async with StandaloneAsyncSessionLocal() as db:
            outbox_repo = Gmail_Outbox_Transaction_Repository(db=db)
            gmail_repo = Gmail_Transaction_Repository(db=db)

            logger.info("[2/5] Fetching outbox record and marking PROCESSING (outbox_id=%s)", outbox_uuid)
            outbox_tx = await outbox_repo.get_outbox_transaction_by_id(outbox_uuid)
            await outbox_repo.update_outbox_transaction_status(
                outbox_uuid, OutboxProcessStatus.PROCESSING
            )

            logger.info(
                "[3/5] Fetching raw Gmail transaction (raw_id=%s)",
                outbox_tx.gmail_transaction_raw_id,
            )
            gmail_tx = await gmail_repo.get_gmail_transaction_by_id(
                outbox_tx.gmail_transaction_raw_id
            )

        cleaned_body = (
            _clean_email_html(gmail_tx.gmail_html_raw)
            or gmail_tx.gmail_message_snippet
        )
        qwen_input = (
            f"Subject: {gmail_tx.gmail_subject}\n"
            f"From: {gmail_tx.email_sender}\n"
            f"Body: {cleaned_body}"
        )

        logger.info(
            "[4/5] Sending cleaned email (%d chars, down from %d raw chars) to Qwen (model=%s, host=%s)",
            len(qwen_input),
            len(gmail_tx.gmail_html_raw),
            settings.MODEL_NAME,
            settings.OLLAMA_HOST,
        )
        _set_task_state(
            task,
            "CALLING_QWEN",
            step="calling_qwen",
            outbox_id=str(outbox_uuid),
            model=settings.MODEL_NAME,
        )

        started_at = time.perf_counter()
        result = await asyncio.to_thread(process_with_qwen, qwen_input)
        elapsed_s = time.perf_counter() - started_at

        logger.info(
            "[5/5] Qwen response received in %.2fs for outbox_id=%s: %s",
            elapsed_s,
            outbox_uuid,
            result,
        )
        _set_task_state(
            task,
            "FINALIZING",
            step="marking_completed",
            outbox_id=str(outbox_uuid),
            elapsed_seconds=round(elapsed_s, 2),
        )

        await _update_outbox_status(outbox_uuid, OutboxProcessStatus.COMPLETED)
        return result
    except (Ollama_Connection_Exception, Ollama_Response_Exception) as exc:
        logger.warning(
            "Retryable Qwen error for outbox_id=%s (attempt %s/%s): %s",
            outbox_uuid,
            getattr(getattr(task, "request", None), "retries", 0) + 1,
            getattr(task, "max_retries", 3),
            exc.be_message or exc.fe_message,
        )
        await _update_outbox_status(outbox_uuid, OutboxProcessStatus.RETRY)
        raise
    except Exception as e:
        logger.exception("Task failed while processing outbox_id=%s", outbox_uuid)
        await _update_outbox_status(outbox_uuid, OutboxProcessStatus.FAILED)
        raise Task_Gmail_Processing_Error(
            details={"message": "Issue while processing the email"},
            fe_message="Issue while processing the email",
            be_message=f"There is an issue occurred in task while processing an email transaction: {e}",
        ) from e
    finally:
        await close_database()


@celery_app.task(
    bind=True,
    autoretry_for=(Ollama_Connection_Exception, Ollama_Response_Exception),
    retry_backoff=True,
    max_retries=3,
)
def task_process_email_transaction(self, outbox_gmail_transaction_id: str | uuid.UUID):
    outbox_uuid = uuid.UUID(str(outbox_gmail_transaction_id))
    return asyncio.run(_process_email_transaction(outbox_uuid, task=self))
