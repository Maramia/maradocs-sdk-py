from __future__ import annotations

from maradocs.models.webview import (
    WebviewAddFileRequest,
    WebviewAddFileResponse,
    WebviewOpenRequest,
    WebviewOpenResponse,
    WebviewResultsResponse,
    WebviewStatusResponse,
)
from maradocs.models.workspace import (
    WorkspaceCreateRequest,
    WorkspaceCreateResponse,
    WorkspaceDeleteRequest,
    WorkspaceDeleteResponse,
)
from maradocs.transport import AsyncTransport, SyncTransport


class WorkspaceEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def create(self, req: WorkspaceCreateRequest | None = None) -> WorkspaceCreateResponse:
        body = req or WorkspaceCreateRequest()
        return self._t.post_json("/workspace", body, WorkspaceCreateResponse)

    def delete(self, req: WorkspaceDeleteRequest) -> None:
        self._t.delete_json("/workspace", req, WorkspaceDeleteResponse)


class AsyncWorkspaceEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(
        self, req: WorkspaceCreateRequest | None = None
    ) -> WorkspaceCreateResponse:
        body = req or WorkspaceCreateRequest()
        return await self._t.post_json("/workspace", body, WorkspaceCreateResponse)

    async def delete(self, req: WorkspaceDeleteRequest) -> None:
        await self._t.delete_json("/workspace", req, WorkspaceDeleteResponse)


class WebviewEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def open(self, req: WebviewOpenRequest) -> WebviewOpenResponse:
        return self._t.post_json("/webview", req, WebviewOpenResponse)

    def add_file(self, req: WebviewAddFileRequest) -> WebviewAddFileResponse:
        return self._t.put_json("/webview", req, WebviewAddFileResponse)

    def status(self) -> WebviewStatusResponse:
        return self._t.get_json("/webview/status", WebviewStatusResponse)

    def results(self) -> WebviewResultsResponse:
        return self._t.get_json("/webview/results", WebviewResultsResponse)


class AsyncWebviewEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def open(self, req: WebviewOpenRequest) -> WebviewOpenResponse:
        return await self._t.post_json("/webview", req, WebviewOpenResponse)

    async def add_file(self, req: WebviewAddFileRequest) -> WebviewAddFileResponse:
        return await self._t.put_json("/webview", req, WebviewAddFileResponse)

    async def status(self) -> WebviewStatusResponse:
        return await self._t.get_json("/webview/status", WebviewStatusResponse)

    async def results(self) -> WebviewResultsResponse:
        return await self._t.get_json("/webview/results", WebviewResultsResponse)
