import json
from fastapi import FastAPI, Header, HTTPException, Request

@app.post("/api/webhooks/gmail-pubsub")
async def gmail_pubsub_push(
    request: Request,
    authorization: str | None = Header(default=None),
    x_goog_pubsub_message_id: str | None = Header(default=None),
    x_goog_pubsub_publish_time: str | None = Header(default=None),
):
    # 1. Verify Google-signed OIDC JWT (unchanged)
    verify_pubsub_oidc(authorization)

    # 2. Read raw bytes directly (avoids Content-Type: application/octet-stream issues)
    raw_body = await request.body()
    try:
        decoded = json.loads(raw_body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=400, detail=f"Invalid JSON payload: {exc}")

    email_address = decoded.get("emailAddress")
    history_id = str(decoded.get("historyId", ""))

    if not x_goog_pubsub_message_id or not history_id:
        return {"status": "ignored", "reason": "missing_identifiers"}

    # 3. Idempotent insert into Postgres ingestion_outbox
    pool = await get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            """
            INSERT INTO ingestion_outbox (
                source,
                external_id,
                history_id,
                raw_payload,
                status
            )
            VALUES ('gmail_pubsub', $1, $2, $3::jsonb, 'pending')
            ON CONFLICT (source, external_id) DO NOTHING
            """,
            x_goog_pubsub_message_id,
            history_id,
            json.dumps({
                "emailAddress": email_address,
                "historyId": history_id,
                "publishTime": x_goog_pubsub_publish_time,
            }),
        )

    return {"status": "ok", "message_id": x_goog_pubsub_message_id}