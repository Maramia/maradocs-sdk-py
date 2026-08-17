from __future__ import annotations

import httpx

from maradocs._util import effective_timeout_ms
from maradocs.request_options import RequestOptions
from maradocs.transport import _httpx_timeout


class HealthcheckEp:
    """Unauthenticated health probes (GET /healthcheck/ping)."""

    def __init__(self, api_url_with_version: str, timeout_ms: int | None = None) -> None:
        self._base = api_url_with_version.rstrip("/")
        self._timeout_ms = timeout_ms

    def ping(self, request_options: RequestOptions | None = None) -> bool:
        timeout_ms = effective_timeout_ms(request_options, self._timeout_ms)
        with httpx.Client() as client:
            resp = client.get(
                f"{self._base}/healthcheck/ping",
                timeout=_httpx_timeout(timeout_ms),
            )
        return 200 <= resp.status_code < 300


class AsyncHealthcheckEp:
    def __init__(self, api_url_with_version: str, timeout_ms: int | None = None) -> None:
        self._base = api_url_with_version.rstrip("/")
        self._timeout_ms = timeout_ms

    async def ping(self, request_options: RequestOptions | None = None) -> bool:
        timeout_ms = effective_timeout_ms(request_options, self._timeout_ms)
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                f"{self._base}/healthcheck/ping",
                timeout=_httpx_timeout(timeout_ms),
            )
        return 200 <= resp.status_code < 300
