# httpx-api-client

A simple Python package to make API calls using httpx.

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
