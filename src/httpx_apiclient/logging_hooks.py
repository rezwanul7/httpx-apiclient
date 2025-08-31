import httpx
import logging

logger = logging.getLogger("httpx_apiclient")
logging.basicConfig(level=logging.DEBUG)

def log_request(request: httpx.Request):
    logger.debug(f"Request: {request.method} {request.url}")
    logger.debug(f"Headers: {request.headers}")
    if request.content:
        try:
            logger.debug(f"Body: {request.content.decode()}")
        except Exception:
            logger.debug("Request body could not be decoded.")

def log_response(response: httpx.Response):
    request = response.request
    logger.debug(f"Response: {response.status_code} {request.method} {request.url}")
    logger.debug(f"Headers: {response.headers}")
    try:
        logger.debug(f"Body: {response.text}")
    except Exception:
        logger.debug("Response body could not be decoded.")