import logging
import json
import httpx
from pprint import pformat

logger = logging.getLogger("httpx_apiclient")
logging.basicConfig(level=logging.DEBUG)
logging.getLogger("httpcore").setLevel(logging.INFO)

def pretty_json(data: bytes | str) -> str:
    """Attempt to pretty-print JSON, fallback to raw string."""
    try:
        if isinstance(data, bytes):
            data = data.decode()
        return json.dumps(json.loads(data), indent=2)
    except Exception:
        return str(data)

def log_request(request: httpx.Request):
    logger.debug(f"\n----- HTTP Request -----\nMethod: {request.method}\nURL: {request.url}")
    logger.debug(f"Headers:\n{pformat(dict(request.headers))}")
    if request.content:
        logger.debug(f"Body:\n{pretty_json(request.content)}")
    logger.debug("------------------------")

def log_response(response: httpx.Response):
    request = response.request
    logger.debug(f"\n----- HTTP Response -----\nStatus: {response.status_code} | {request.method} {request.url}")
    logger.debug(f"Headers:\n{pformat(dict(response.headers))}")
    try:
        logger.debug(f"Body:\n{pretty_json(response.text)}")
    except Exception:
        logger.debug("Response body could not be decoded.")
    logger.debug("-------------------------")
