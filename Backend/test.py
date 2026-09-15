import httpx
import jwt
from datetime import datetime, timedelta, timezone

N8N_WEBHOOK_URL = "http://localhost:5678/webhook-test/043b65bb-3cc6-497a-b407-551990dd3f22"

JWT_SECRET = "expensetrackern8n"


def create_n8n_token() -> str:
    now = datetime.now(timezone.utc)

    payload = {
        "iss": "expense-tracker-api",
        "aud": "n8n",
        "iat": now,
        "exp": now + timedelta(minutes=5),
    }

    return jwt.encode(
        payload,
        JWT_SECRET,
        algorithm="HS256",
    )


async def send_notification_to_n8n():

    token = create_n8n_token()

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }

    body = {
        "event": "RENT_PAYMENT_RECEIVED",
        "tenant": {
            "id": "TEN001",
            "name": "Rahul",
            "phone": "919876543210"
        },
        "rent": {
            "period": "August 2026",
            "amount": 25000
        },
        "payment": {
            "reference": "UPI123456",
            "date": "2026-08-29"
        }
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(
            N8N_WEBHOOK_URL,
            headers=headers,
            json=body,
        )

        response.raise_for_status()

        return response.json()



{
  "messaging_product": "whatsapp",
  "to": "919113961208",
  "type": "template",
  "template": {
    "name": "rent_payment_reminder",
    "language": {
      "code": "en"
    },
    "components": [
      {
        "type": "body",
        "parameters": [
          {
            "type": "text",
            "text": "Nandan"
          },
          {
            "type": "text",
            "text": "8000"
          },
          {
            "type": "text",
            "text": "Hanumanilaya"
          },
          {
            "type": "text",
            "text": "10-09-2026"
          }
        ]
      }
    ]
  }
}