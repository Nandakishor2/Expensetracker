# modules/gcp/auth.py
import os
from fastapi import Header, HTTPException
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token
from core.settings import settings

from .exception import OIDC_Verification_Exception,Authorization_Exception , Invalid_OIDC_Token_Exception
import logging
# Reuse the HTTP session so Google's public certs are cached across requests
_google_request = google_requests.Request()
def verify_pubsub_oidc(authorization: str | None = Header(default=None)) -> dict:
    """
    FastAPI dependency that verifies Google Cloud Pub/Sub's OIDC Bearer token.
    Returns the decoded JWT claims if valid; otherwise raises 401 / 403.
    """
    try:
        if not authorization or not authorization.startswith("Bearer "):
            raise Authorization_Exception(
                details={},
                fe_message="Could not find Auth Token or In-Valid Auth Token",
                be_message=f"Could not find Auth Token or In-Valid Auth Token: {str(authorization)}"
            )

        token = authorization.split(" ", 1)[1].strip()
        if not token:
            raise Authorization_Exception(
                details={},
                fe_message="Empty bearer token.",
                be_message=f"Empty bearer token: {str(authorization)}"
            )

        try:
            # Verifies Google's signature, expiry, issuer, and audience
            claims = id_token.verify_oauth2_token(
                token,
                _google_request,
                audience=settings.PUBSUB_PUSH_AUDIENCE,
            )
        except ValueError as exc:
            raise Invalid_OIDC_Token_Exception(
                details={},
                fe_message="Invalid OIDC token.",
                be_message=f"Invalid OIDC token: Token : {token} \n audience : {settings.PUBSUB_PUSH_AUDIENCE}"
            )

        # Confirm the token came from your specific GCP service account
        if not claims.get("email_verified"):
            raise Authorization_Exception(
                details={},
                fe_message="Token email is not verified",
                be_message=f"Token email is not verified: {str(claims)}"
            )

        if claims.get("email") != settings.PUBSUB_PUSH_SA_EMAIL:
            raise Authorization_Exception(
                details={},
                fe_message="Unexpected service account email",
                be_message=f"Unexpected service account email: {str(claims)}"
            )

        return claims
    except Invalid_OIDC_Token_Exception:
        raise

    except Authorization_Exception:
        raise

    
    except Exception as e:
        logging.error("Some error occoured while ODIC Verification")
        raise OIDC_Verification_Exception(
            details={},
            fe_message="ODIC Verification failed",
            be_message=f"ODIC Verification failed: {str(authorization)}"
        )
