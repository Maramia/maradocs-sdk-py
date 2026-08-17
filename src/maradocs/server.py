from __future__ import annotations

from maradocs.api_url import DEFAULT_API_URL_V1
from maradocs.ep_account import AccountEp, AsyncAccountEp
from maradocs.ep_healthcheck import AsyncHealthcheckEp, HealthcheckEp
from maradocs.ep_workspace_webview import (
    AsyncWebviewEp,
    AsyncWorkspaceEp,
    WebviewEp,
    WorkspaceEp,
)
from maradocs.transport import AsyncTransport, SyncTransport


class MaraDocsServer:
    """Account-scoped MaraDocs server client (sync)."""

    def __init__(
        self,
        secret_key: str,
        *,
        api_url_with_version: str | None = None,
        timeout_ms: int | None = None,
    ) -> None:
        api = (api_url_with_version or DEFAULT_API_URL_V1).strip()
        self._transport = SyncTransport(secret_key, api, timeout_ms)
        self.healthcheck = HealthcheckEp(api, timeout_ms)
        self.account = AccountEp(self._transport)
        self.workspace = WorkspaceEp(self._transport)
        self.webview = WebviewEp(self._transport)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> MaraDocsServer:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncMaraDocsServer:
    """Account-scoped MaraDocs server client (async)."""

    def __init__(
        self,
        secret_key: str,
        *,
        api_url_with_version: str | None = None,
        timeout_ms: int | None = None,
    ) -> None:
        api = (api_url_with_version or DEFAULT_API_URL_V1).strip()
        self._transport = AsyncTransport(secret_key, api, timeout_ms)
        self.healthcheck = AsyncHealthcheckEp(api, timeout_ms)
        self.account = AsyncAccountEp(self._transport)
        self.workspace = AsyncWorkspaceEp(self._transport)
        self.webview = AsyncWebviewEp(self._transport)

    async def aclose(self) -> None:
        await self._transport.aclose()

    async def __aenter__(self) -> AsyncMaraDocsServer:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()


__all__ = ["MaraDocsServer", "AsyncMaraDocsServer"]
