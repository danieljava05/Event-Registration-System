from datetime import datetime,timedelta
import jwt
from src.config import Config
import uuid
import logging


def create_access_token(userData : dict, expiry : timedelta = None, refresh : bool = False):
    payload = {}
    payload["user"] = userData
    payload["exp"] = datetime.now() + (expiry if expiry is not None else timedelta(seconds=Config.EXPIRY_SECONDS))
    payload["jti"] = str(uuid.uuid4())
    payload["refresh"] = refresh

    token = jwt.encode(
        payload=payload,
        key=Config.JWT_KEY,
        algorithm=Config.JWT_ALGORITHM
    )
    return token

def decode_token(token: str) -> dict:
    try:
        token_data = jwt.decode(
            jwt=token,
            key=Config.JWT_KEY,
            algorithms=[Config.JWT_ALGORITHM]
        )

        return token_data

    except jwt.PyJWKError as e:
        logging.exception(e)
        return None;

