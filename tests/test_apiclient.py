import pytest
import httpx
from httpx_apiclient import ApiClient


@pytest.fixture
def mock_client(mocker):
    """Fixture to patch httpx.Client inside ApiClient."""
    mock = mocker.patch("httpx.Client")
    instance = mock.return_value
    # Configure default mocked response
    response = mocker.Mock(spec=httpx.Response)
    response.json.return_value = {"success": True}
    response.raise_for_status.return_value = None
    instance.get.return_value = response
    instance.post.return_value = response
    instance.patch.return_value = response
    instance.delete.return_value = response
    return instance


def test_get_request(mock_client):
    client = ApiClient("https://api.example.com")
    result = client.get("/items", params={"q": "test"})
    mock_client.get.assert_called_once_with("/items", params={"q": "test"})
    assert result == {"success": True}


def test_post_request(mock_client):
    client = ApiClient("https://api.example.com")
    result = client.post("/items", data={"name": "foo"})
    mock_client.post.assert_called_once_with("/items", json={"name": "foo"})
    assert result == {"success": True}


def test_patch_request(mock_client):
    client = ApiClient("https://api.example.com")
    result = client.patch("/items/1", data={"name": "bar"})
    mock_client.patch.assert_called_once_with("/items/1", json={"name": "bar"})
    assert result == {"success": True}


def test_delete_request(mock_client):
    client = ApiClient("https://api.example.com")
    result = client.delete("/items/1")
    mock_client.delete.assert_called_once_with("/items/1")
    assert result == {"success": True}