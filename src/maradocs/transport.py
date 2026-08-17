from __future__ import annotations

import json
from typing import Any, TypeVar

import httpx
from pydantic import BaseModel
from pydantic import ValidationError as PydanticValidationError

from maradocs._util import MAX_POLL_RETRIES, effective_timeout_ms, truncate
from maradocs.errors import (
    ApiError,
    ApiErrorException,
    HttpErrorResponse,
    MaraDocsError,
    PollTimeoutError,
)
from maradocs.request_options import RequestOptions

T = TypeVar("T", bound=BaseModel)


def _httpx_timeout(timeout_ms: int | None) -> httpx.Timeout | None:
    if timeout_ms is None:
        return None
    return httpx.Timeout(timeout_ms / 1000.0)


def _parse_success(body: bytes, model: type[T] | None) -> T | None:
    text = body.strip()
    if not text or text == b"null" or text == "null":
        return None
    if model is None:
        return None
    return model.model_validate_json(body)


def _raise_for_body(status_code: int, body: bytes) -> None:
    try:
        parsed = HttpErrorResponse.model_validate_json(body)
    except (PydanticValidationError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ApiErrorException(
            status_code,
            ApiError(code=status_code, name="HttpError", message=truncate(body)),
        ) from exc
    if parsed.api_error.name:
        raise ApiErrorException.from_http_response(parsed)
    raise MaraDocsError(f"HTTP error: {status_code} {truncate(body)}")


def _require_model(out: T | None) -> T:
    if out is None:
        raise MaraDocsError("empty response body")
    return out


class SyncTransport:
    """Synchronous HTTP transport (mirrors Go/TS FetchWrapper)."""

    def __init__(
        self,
        jwt: str,
        api_url_with_version: str,
        timeout_ms: int | None = None,
        client: httpx.Client | None = None,
    ) -> None:
        self._jwt = jwt
        self.api_url_with_version = api_url_with_version.rstrip("/")
        self._default_timeout_ms = timeout_ms
        self._owns_client = client is None
        self._client = client or httpx.Client()

    def close(self) -> None:
        if self._owns_client:
            self._client.close()

    def __enter__(self) -> SyncTransport:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    @property
    def client(self) -> httpx.Client:
        return self._client

    @property
    def default_timeout_ms(self) -> int | None:
        return self._default_timeout_ms

    def _headers(self, with_json: bool) -> dict[str, str]:
        h = {"Authorization": f"Bearer {self._jwt}"}
        if with_json:
            h["Content-Type"] = "application/json"
        return h

    def _request(
        self,
        method: str,
        path: str,
        body: BaseModel | dict[str, Any] | list[Any] | None,
        model: type[T] | None,
        timeout_ms: int | None,
    ) -> T | None:
        url = self.api_url_with_version + path
        content = None
        if body is not None:
            if isinstance(body, BaseModel):
                content = body.model_dump_json(by_alias=True, exclude_none=True)
            else:
                content = json.dumps(body)
        try:
            resp = self._client.request(
                method,
                url,
                content=content,
                headers=self._headers(body is not None),
                timeout=_httpx_timeout(timeout_ms),
            )
        except httpx.TimeoutException as exc:
            raise TimeoutError(f"Request timeout after {timeout_ms}ms") from exc

        raw = resp.content
        if resp.status_code in (200, 201):
            return _parse_success(raw, model)

        _raise_for_body(resp.status_code, raw)
        return None  # unreachable

    def get_json(
        self,
        path: str,
        model: type[T],
        request_options: RequestOptions | None = None,
    ) -> T:
        return _require_model(
            self._request(
                "GET",
                path,
                None,
                model,
                effective_timeout_ms(request_options, self._default_timeout_ms),
            )
        )

    def post_json(
        self,
        path: str,
        body: BaseModel | dict[str, Any] | list[Any] | None,
        model: type[T],
        request_options: RequestOptions | None = None,
    ) -> T:
        return _require_model(
            self._request(
                "POST",
                path,
                body,
                model,
                effective_timeout_ms(request_options, self._default_timeout_ms),
            )
        )

    def put_json(
        self,
        path: str,
        body: BaseModel | None,
        model: type[T],
        request_options: RequestOptions | None = None,
    ) -> T:
        return _require_model(
            self._request(
                "PUT",
                path,
                body,
                model,
                effective_timeout_ms(request_options, self._default_timeout_ms),
            )
        )

    def patch_json(
        self,
        path: str,
        body: BaseModel | None,
        model: type[T] | None,
        request_options: RequestOptions | None = None,
    ) -> T | None:
        return self._request(
            "PATCH",
            path,
            body,
            model,
            effective_timeout_ms(request_options, self._default_timeout_ms),
        )

    def delete_json(
        self,
        path: str,
        body: BaseModel | None,
        model: type[T] | None,
        request_options: RequestOptions | None = None,
    ) -> T | None:
        return self._request(
            "DELETE",
            path,
            body,
            model,
            effective_timeout_ms(request_options, self._default_timeout_ms),
        )

    def poll_result(
        self,
        path: str,
        model: type[T],
        request_options: RequestOptions | None = None,
    ) -> T:
        timeout_ms = effective_timeout_ms(request_options, self._default_timeout_ms)
        retries = 0
        while True:
            try:
                resp = self._client.get(
                    self.api_url_with_version + path,
                    headers=self._headers(False),
                    timeout=_httpx_timeout(timeout_ms),
                )
            except httpx.TimeoutException as exc:
                raise TimeoutError(f"Request timeout after {timeout_ms}ms") from exc

            raw = resp.content
            if resp.status_code == 200:
                return _require_model(_parse_success(raw, model))
            if resp.status_code == 202:
                retries += 1
                if retries > MAX_POLL_RETRIES:
                    raise PollTimeoutError("failed processing the request in a reasonable time")
                continue
            _raise_for_body(resp.status_code, raw)


class AsyncTransport:
    """Asynchronous HTTP transport."""

    def __init__(
        self,
        jwt: str,
        api_url_with_version: str,
        timeout_ms: int | None = None,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        self._jwt = jwt
        self.api_url_with_version = api_url_with_version.rstrip("/")
        self._default_timeout_ms = timeout_ms
        self._owns_client = client is None
        self._client = client or httpx.AsyncClient()

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()

    async def __aenter__(self) -> AsyncTransport:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()

    @property
    def client(self) -> httpx.AsyncClient:
        return self._client

    @property
    def default_timeout_ms(self) -> int | None:
        return self._default_timeout_ms

    def _headers(self, with_json: bool) -> dict[str, str]:
        h = {"Authorization": f"Bearer {self._jwt}"}
        if with_json:
            h["Content-Type"] = "application/json"
        return h

    async def _request(
        self,
        method: str,
        path: str,
        body: BaseModel | dict[str, Any] | list[Any] | None,
        model: type[T] | None,
        timeout_ms: int | None,
    ) -> T | None:
        url = self.api_url_with_version + path
        content = None
        if body is not None:
            if isinstance(body, BaseModel):
                content = body.model_dump_json(by_alias=True, exclude_none=True)
            else:
                content = json.dumps(body)
        try:
            resp = await self._client.request(
                method,
                url,
                content=content,
                headers=self._headers(body is not None),
                timeout=_httpx_timeout(timeout_ms),
            )
        except httpx.TimeoutException as exc:
            raise TimeoutError(f"Request timeout after {timeout_ms}ms") from exc

        raw = resp.content
        if resp.status_code in (200, 201):
            return _parse_success(raw, model)

        _raise_for_body(resp.status_code, raw)
        return None

    async def get_json(
        self,
        path: str,
        model: type[T],
        request_options: RequestOptions | None = None,
    ) -> T:
        return _require_model(
            await self._request(
                "GET",
                path,
                None,
                model,
                effective_timeout_ms(request_options, self._default_timeout_ms),
            )
        )

    async def post_json(
        self,
        path: str,
        body: BaseModel | dict[str, Any] | list[Any] | None,
        model: type[T],
        request_options: RequestOptions | None = None,
    ) -> T:
        return _require_model(
            await self._request(
                "POST",
                path,
                body,
                model,
                effective_timeout_ms(request_options, self._default_timeout_ms),
            )
        )

    async def put_json(
        self,
        path: str,
        body: BaseModel | None,
        model: type[T],
        request_options: RequestOptions | None = None,
    ) -> T:
        return _require_model(
            await self._request(
                "PUT",
                path,
                body,
                model,
                effective_timeout_ms(request_options, self._default_timeout_ms),
            )
        )

    async def patch_json(
        self,
        path: str,
        body: BaseModel | None,
        model: type[T] | None,
        request_options: RequestOptions | None = None,
    ) -> T | None:
        return await self._request(
            "PATCH",
            path,
            body,
            model,
            effective_timeout_ms(request_options, self._default_timeout_ms),
        )

    async def delete_json(
        self,
        path: str,
        body: BaseModel | None,
        model: type[T] | None,
        request_options: RequestOptions | None = None,
    ) -> T | None:
        return await self._request(
            "DELETE",
            path,
            body,
            model,
            effective_timeout_ms(request_options, self._default_timeout_ms),
        )

    async def poll_result(
        self,
        path: str,
        model: type[T],
        request_options: RequestOptions | None = None,
    ) -> T:
        timeout_ms = effective_timeout_ms(request_options, self._default_timeout_ms)
        retries = 0
        while True:
            try:
                resp = await self._client.get(
                    self.api_url_with_version + path,
                    headers=self._headers(False),
                    timeout=_httpx_timeout(timeout_ms),
                )
            except httpx.TimeoutException as exc:
                raise TimeoutError(f"Request timeout after {timeout_ms}ms") from exc

            raw = resp.content
            if resp.status_code == 200:
                return _require_model(_parse_success(raw, model))
            if resp.status_code == 202:
                retries += 1
                if retries > MAX_POLL_RETRIES:
                    raise PollTimeoutError("failed processing the request in a reasonable time")
                continue
            _raise_for_body(resp.status_code, raw)
