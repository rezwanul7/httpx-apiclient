from typing import Optional, Dict, Any, Type, TypeVar, Union, List
import httpx
from httpx import Response
from pydantic import BaseModel

from httpx_apiclient.logging_hooks import log_request, log_response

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
            debug: bool = False,
            event_hooks: Optional[Dict[str, list]] = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.headers = headers or {}

        # Merge hooks
        self._final_hooks = event_hooks.copy() if event_hooks else {"request": [], "response": []}
        if debug:
            self._final_hooks.setdefault("request", []).append(log_request)
            self._final_hooks.setdefault("response", []).append(log_response)

        # Sync client
        if transport is None:
            transport = httpx.HTTPTransport(retries=transport_level_retries)
        self._sync_client = httpx.Client(
            base_url=self.base_url,
            headers=self.headers,
            timeout=DEFAULT_TIMEOUT,
            transport=transport,
            event_hooks=self._final_hooks,
        )

        # Async client
        if async_transport is None:
            async_transport = httpx.AsyncHTTPTransport(retries=transport_level_retries)
        self._async_client = httpx.AsyncClient(
            base_url=self.base_url,
            headers=self.headers,
            timeout=DEFAULT_TIMEOUT,
            transport=async_transport,
            event_hooks=self._final_hooks,
        )

    # --------------------
    # Close methods
    # --------------------
    def close(self):
        """Close sync client."""
        self._sync_client.close()

    async def aclose(self):
        """Close async client."""
        await self._async_client.aclose()
        self._sync_client.close()

    # --------------------
    # Sync context management
    # --------------------
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    # --------------------
    # Async context management
    # --------------------
    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.aclose()


    # --------------------
    # Internal generic request methods
    # --------------------
    def _sync_request(
            self,
            method: str,
            path: str,
            **kwargs,
    ) -> Response:
        response = self._sync_client.request(method.upper(), path.lstrip("/"), **kwargs)
        response.raise_for_status()
        return response

    async def _async_request(
            self,
            method: str,
            path: str,
            **kwargs,
    ) -> Response:
        response = await self._async_client.request(method.upper(), path.lstrip("/"), **kwargs)
        response.raise_for_status()
        return response

    # --------------------
    # Typed response parsing
    # --------------------
    def _parse(self, response: Response, model: Type[T]) -> Union[T, List[T]]:
        data = response.json()
        if isinstance(data, list):
            return [model.model_validate(item) for item in data]
        return model.model_validate(data)

    # --------------------
    # User-friendly sync methods
    # --------------------
    def request(self, method: str, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        resp = self._sync_request(method, path, **kwargs)
        return self._parse(resp, model) if model else resp

    def get(self, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        return self.request("GET", path, model=model, **kwargs)

    def post(self, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        return self.request("POST", path, model=model, **kwargs)

    def patch(self, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        return self.request("PATCH", path, model=model, **kwargs)

    def delete(self, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        return self.request("DELETE", path, model=model, **kwargs)

    # --------------------
    # Async methods
    # --------------------
    async def async_request(self, method: str, path: str, model: Type[T] = None, **kwargs) -> Union[
        Response, T, List[T]]:
        resp = await self._async_request(method, path, **kwargs)
        return self._parse(resp, model) if model else resp

    async def async_get(self, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        return await self.async_request("GET", path, model=model, **kwargs)

    async def async_post(self, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        return await self.async_request("POST", path, model=model, **kwargs)

    async def async_patch(self, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        return await self.async_request("PATCH", path, model=model, **kwargs)

    async def async_delete(self, path: str, model: Type[T] = None, **kwargs) -> Union[Response, T, List[T]]:
        return await self.async_request("DELETE", path, model=model, **kwargs)
