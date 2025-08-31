# Exception Hierarchy

Our exception hierarchy is structured as follows:

- **HTTPError**
    - **RequestError**
        - **TransportError**
            - **TimeoutException**
                - ConnectTimeout
                - ReadTimeout
                - WriteTimeout
                - PoolTimeout
            - **NetworkError**
                - ConnectError
                - ReadError
                - WriteError
                - CloseError
            - **ProtocolError**
                - LocalProtocolError
                - RemoteProtocolError
            - ProxyError
            - UnsupportedProtocol
        - DecodingError
        - TooManyRedirects
    - **HTTPStatusError**
- InvalidURL
- CookieConflict
- **StreamError**
    - StreamConsumed
    - StreamClosed
    - ResponseNotRead
    - RequestNotRead

## Two broad categories to be aware of

1. **Request Errors**: These errors occur during the request/response cycle, typically due to network issues, timeouts,
   or protocol violations. They are subclasses of `RequestError`.
2. **HTTP Status Errors**: These errors are raised when the server responds with an HTTP status code that indicates an
   error (e.g., 4xx or 5xx). They are subclasses of `HTTPStatusError`.


```python

import logging
import httpx

# Make an HTTPX request
try:
    response = httpx.get("https://www.example.com/")
    response.raise_for_status()  # Raise an exception for 4xx/5xx responses
    print(f"Request successful: {response.status_code}")
except httpx.HTTPStatusError as e:
    print(f"HTTP error occurred: {e.response.status_code} - {e.response.text}")
except httpx.RequestError as e:
    print(f"An error occurred while requesting {e.request.url!r}: {e}")

```