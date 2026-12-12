
# Email Processing Outbox – Status Lifecycle

## 1. Status Definitions

| Status | Category | Trigger / When It Occurs | Worker / Beat Behavior |
| --- | --- | --- | --- |
| `PENDING` | Initial | Immediately when Pub/Sub writes `raw_emails` and `outbox_email_process` to Cloud SQL, before pushing to Redis. | Pushed directly to Redis via `.delay()`, or swept by Celery Beat if Redis was down at insert time. |
| `QUEUED` *(Optional)* | In-Flight | Immediately after `.delay()` succeeds and returns a Celery `task_id`. | Distinguishes rows safely sitting in Redis from rows that failed to enqueue. Beat ignores these unless stuck for more than 15 minutes. |
| `PROCESSING` | In-Flight | The moment a Celery worker picks up the task and locks the row (`locked_at = NOW()`). | Prevents Beat from double-enqueueing while Ollama runs inference (~4–8 seconds). Reclaimed by Beat if `locked_at` exceeds the configured timeout (worker crash recovery). |
| `RETRY` | Recoverable | A transient error occurs (e.g., Ollama connection refused, HTTP timeout, Cloud SQL blip) and `retry_count < MAX_RETRIES`. | Celery retries with exponential backoff, or Beat re-queues once `next_retry_at <= NOW()`. |
| `COMPLETED` | Terminal | Transaction parsed successfully (via regex or Ollama), canonical `transactions` row upserted, and `transaction_sources` link committed. | Processing complete. Never touched again by workers or Beat. |
| `IGNORED` | Terminal | Email is valid but confirmed not to be a financial transaction (`is_financial_transaction = False`), e.g., promotions, OTPs, newsletters, or statements. | Processing complete. Keeps `FAILED` metrics clean without triggering alerts. |
| `FAILED` | Terminal | An unrecoverable error occurs (e.g., `retry_count >= MAX_RETRIES`, invalid/corrupt MIME payload, or Pydantic validation failure after retries). | Halts automatic retries. Surfaces in the admin/error view for manual inspection or replay. |

---

## 2. Status Categories

| Category | Statuses | Description |
| --- | --- | --- |
| Initial | `PENDING` | Newly inserted record awaiting enqueue. |
| In-Flight | `QUEUED`, `PROCESSING` | Task is queued or actively being processed. |
| Recoverable | `RETRY` | Temporary failure; eligible for another attempt. |
| Terminal (Success) | `COMPLETED` | Transaction successfully processed. |
| Terminal (Skipped) | `IGNORED` | Valid email, but not a financial transaction. |
| Terminal (Failure) | `FAILED` | Automatic processing stopped; manual intervention required. |

---

## 3. Status Lifecycle

\`\`\`mermaid
flowchart TD
    A["PENDING"] --> B["QUEUED (Optional)"]
    A --> C["PROCESSING"]
    B --> C

    C -->|Success| D["COMPLETED"]
    C -->|Not a financial email| E["IGNORED"]
    C -->|Transient error| F["RETRY"]
    C -->|Unrecoverable error| G["FAILED"]

    F -->|Retry eligible| B
    F -->|Retry limit exceeded| G

    C -.->|Worker crash / Lock timeout| B
\`\`\`

---

## 4. Terminal vs Non-Terminal States

### Non-Terminal States

- `PENDING`
- `QUEUED`
- `PROCESSING`
- `RETRY`

These states require further processing or recovery.

### Terminal States

- `COMPLETED`
- `IGNORED`
- `FAILED`

These states do not participate in automatic processing or retry scheduling.

---

## 5. Important Implementation Rules

1. **Atomic persistence:** Insert the raw email and its outbox record within the same database transaction.
2. **Reliable enqueueing:** Never assume Redis enqueueing succeeded until `.delay()` returns successfully.
3. **Worker locking:** Update the status to `PROCESSING` and set `locked_at` atomically before processing.
4. **Duplicate prevention:** Use conditional database updates or row-level locking to prevent multiple workers from processing the same record.
5. **Retry management:** Maintain `retry_count`, `next_retry_at`, and exponential backoff.
6. **Crash recovery:** Celery Beat must reclaim stale `PROCESSING` records after the configured lock timeout.
7. **Idempotency:** Use database constraints and idempotent upserts to prevent duplicate canonical transactions.
8. **Terminal state protection:** Never automatically re-enqueue `COMPLETED`, `IGNORED`, or `FAILED` records.
