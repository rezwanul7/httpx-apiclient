from typing import Optional, Dict, Any, Type, TypeVar
import httpx
from httpx import Response
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)
DEFAULT_TIMEOUT = 10.0


class ApiClient:
    def __init__(
        self,
        base_url: str,
        headers: Optional[Dict[str, str]] = None,
        transport_level_retries: int = 0,
        transport: Optional[httpx.BaseTransport] = None,
        async_transport: Optional[httpx.BaseTransport] = None,
    ):
        """
        ApiClient constructor.

        Args:
            base_url: Base URL of the API.
            headers: Optional default headers.
            transport_level_retries: Optional transport-level retries (httpx Client) if transport is not provided.
            transport: Optional httpx transport for sync requests.
            async_transport: Optional httpx transport for async requests.
        """
        self.base_url = base_url.rstrip("/")
        self.headers = headers or {}

        # Sync client
        if transport is None:
            transport = httpx.HTTPTransport(retries=transport_level_retries)
        self._sync_client = httpx.Client(
            base_url=self.base_url,
            headers=self.headers,
            timeout=DEFAULT_TIMEOUT,
            transport=transport,
        )

        # Async client
        if async_transport is None:
            async_transport = httpx.AsyncHTTPTransport(retries=transport_level_retries)
        self._async_client = httpx.AsyncClient(
            base_url=self.base_url,
            headers=self.headers,
            timeout=DEFAULT_TIMEOUT,
            transport=async_transport,
        )

    # =======================
    # Sync methods
    # =======================
    def request(self, method: str, path: str, json: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        response = self._sync_client.request(method.upper(), path.lstrip("/"), json=json, **kwargs)
        response.raise_for_status()
        return response

    def get(self, path: str, **kwargs) -> Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> Response:
        return self.request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs) -> Response:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> Response:
        return self.request("DELETE", path, **kwargs)

    # =======================
    # Async methods
    # =======================
    async def async_request(self, method: str, path: str, json: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        response = await self._async_client.request(method.upper(), path.lstrip("/"), json=json, **kwargs)
        response.raise_for_status()
        return response

    async def async_get(self, path: str, **kwargs) -> Response:
        return await self.async_request("GET", path, **kwargs)

    async def async_post(self, path: str, **kwargs) -> Response:
        return await self.async_request("POST", path, **kwargs)

    async def async_patch(self, path: str, **kwargs) -> Response:
        return await self.async_request("PATCH", path, **kwargs)

    async def async_delete(self, path: str, **kwargs) -> Response:
        return await self.async_request("DELETE", path, **kwargs)

    # =======================
    # Typed response parsing
    # =======================
    def parse_response(self, response: Response, model: Type[T]) -> T:
        return model.model_validate(response.json())