from fastapi import FastAPI, Header, HTTPException, Request
import logging

from .response import PubSub_Response
from .exception import Pub_Sub_Exception
from .auth import verify_pubsub_oidc

def handle_pubsub_message(request: Request,
    authorization: str | None = Header(default=None),
    x_goog_pubsub_message_id: str | None = Header(default=None),
    x_goog_pubsub_publish_time: str | None = Header(default=None)) -> PubSub_Response:
    try:
        claims : dict = verify_pubsub_oidc(authorization)    
        
            

    except Exception as e:
        logging.error(f"Error handling pubsub message: {e}")
        raise Pub_Sub_Exception(
            details={},
            fe_message="Some Unknown error occoured while processing your email",
            be_message=str(e)
        )