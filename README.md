# httpx-api-client

A simple Python package to make API calls using httpx.

### ✅ Features

* **Sync & Async** in one class.
* **Retries with exponential backoff**.
* **Timeout support**.
* **Centralized error logging**.
* **Typed responses** using Pydantic.
* Easily extendable for headers, authentication, logging, metrics, or middleware.


## Installation

```bash
pip install httpx-apiclient
```

## Usage

```python
from httpx_apiclient.client import HttpClient

client = HttpClient(base_url="https://api.example.com", headers={"Authorization": "Bearer TOKEN"})

response = client.get("/users")
print(response)
```


