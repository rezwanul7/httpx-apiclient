import httpx
import pytest
import respx
from httpx import ConnectError
from src.httpx_apiclient import ApiClient

BASE_URL = "https://jsonplaceholder.typicode.com"

# -------------------------
# Fixture: ApiClient instance
# -------------------------
@pytest.fixture
def client():
    return ApiClient(base_url=BASE_URL, transport_level_retries=2)  # transport-level retries enabled

# -------------------------
# Test GET request
# -------------------------
@respx.mock
def test_get_request(client):
    endpoint = f"{BASE_URL}/posts/1"
    route = respx.get(endpoint).mock(return_value=httpx.Response(200, json={"id": 1, "title": "Test Post"}))

    response = client.get("/posts/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert route.call_count == 1

# -------------------------
# Test POST request
# -------------------------
@respx.mock
def test_post_request(client):
    endpoint = f"{BASE_URL}/posts"
    payload = {"title": "New Post"}
    route = respx.post(endpoint).mock(return_value=httpx.Response(201, json={"id": 101, **payload}))

    response = client.post("/posts", json=payload)
    assert response.status_code == 201
    assert response.json()["id"] == 101
    assert route.call_count == 1

# -------------------------
# Test PATCH request
# -------------------------
@respx.mock
def test_patch_request(client):
    endpoint = f"{BASE_URL}/posts/1"
    payload = {"title": "Updated Title"}
    route = respx.patch(endpoint).mock(return_value=httpx.Response(200, json={"id": 1, **payload}))

    response = client.patch("/posts/1", json=payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"
    assert route.call_count == 1

# -------------------------
# Test DELETE request
# -------------------------
@respx.mock
def test_delete_request(client):
    endpoint = f"{BASE_URL}/posts/1"
    route = respx.delete(endpoint).mock(return_value=httpx.Response(200, json={}))

    response = client.delete("/posts/1")
    assert response.status_code == 200
    assert route.call_count == 1