from __future__ import annotations

from collections.abc import Callable
from os import PathLike
from typing import BinaryIO, TypeVar

import httpx
from pydantic import BaseModel

from maradocs._util import job_poll_path, resolve_upload_source, truncate
from maradocs.ep_helpers import post_poll_async, post_poll_sync
from maradocs.errors import MaraDocsError, TransferError
from maradocs.models.data import (
    CreateDownloadProxyResult,
    CreateUploadResult,
    DataDownloadDoclingRequest,
    DataDownloadDoclingResponse,
    DataDownloadFlacRequest,
    DataDownloadFlacResponse,
    DataDownloadJpegRequest,
    DataDownloadJpegResponse,
    DataDownloadMarkdownRequest,
    DataDownloadMarkdownResponse,
    DataDownloadMp3Request,
    DataDownloadMp3Response,
    DataDownloadMp4Request,
    DataDownloadMp4Response,
    DataDownloadOdtRequest,
    DataDownloadOdtResponse,
    DataDownloadPdfRequest,
    DataDownloadPdfResponse,
    DataDownloadPngRequest,
    DataDownloadPngResponse,
    DataDownloadTextRequest,
    DataDownloadTextResponse,
    DataDownloadUnvalidatedRequest,
    DataDownloadUnvalidatedResponse,
    DataDownloadWavRequest,
    DataDownloadWavResponse,
    DataMediaTypeRequest,
    DataMediaTypeResponse,
    DataUploadRequest,
    DataUploadResponse,
    VirusScanRequest,
    VirusScanResponse,
)
from maradocs.models.misc import TaskCreatedResponse
from maradocs.request_options import RequestOptions
from maradocs.transport import AsyncTransport, SyncTransport, _httpx_timeout

_TModel = TypeVar("_TModel", bound=BaseModel)


def _noop_progress(_: float) -> None:
    pass


def _require_proxy_url(proxy_url: str | None, kind: str) -> str:
    if not proxy_url:
        raise MaraDocsError(
            f"{kind} proxy mint returned no proxy_url"
        )
    return proxy_url


def _strip_use_proxy(req: _TModel) -> _TModel:
    if getattr(req, "use_proxy", None) is None:
        return req
    return req.model_copy(update={"use_proxy": None})


class DataEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def create_upload(self, req: DataUploadRequest) -> CreateUploadResult:
        body = req.model_copy(update={"use_proxy": True})
        resp = self._t.post_json("/data/upload", body, DataUploadResponse)
        return CreateUploadResult(
            proxy_url=_require_proxy_url(resp.proxy_url, "upload"),
            unvalidated_file_handle=resp.unvalidated_file_handle,
        )

    def upload(
        self,
        file: str | PathLike[str] | BinaryIO,
        *,
        name: str | None = None,
        size: int | None = None,
        on_progress: Callable[[float], None] | None = None,
    ) -> DataUploadResponse:
        on_progress = on_progress or _noop_progress
        file_name, file_size, stream, owns_stream = resolve_upload_source(file, name, size)
        try:
            req = DataUploadRequest(size=file_size, name=file_name or None)
            resp = self._t.post_json("/data/upload", req, DataUploadResponse)
            files: dict[str, tuple[str, BinaryIO, str | None]] = {}
            data = dict(resp.post_header)
            fn = file_name or "upload"
            files["file"] = (fn, stream, None)
            http_resp = self._t.client.post(
                resp.post_url,
                data=data,
                files=files,
                timeout=_httpx_timeout(self._t.default_timeout_ms),
            )
            if http_resp.status_code < 200 or http_resp.status_code >= 300:
                raise TransferError(
                    f"S3 upload failed: {http_resp.status_code} {truncate(http_resp.content)}"
                )
            on_progress(100.0)
            return resp
        finally:
            if owns_stream:
                stream.close()

    def _download_get(
        self,
        url: str,
        headers: dict[str, str],
        on_progress: Callable[[float], None] | None,
    ) -> bytes:
        on_progress = on_progress or _noop_progress
        resp = self._t.client.get(
            url,
            headers=headers,
            timeout=_httpx_timeout(self._t.default_timeout_ms),
        )
        if resp.status_code < 200 or resp.status_code >= 300:
            raise TransferError(
                f"download failed: {resp.status_code} {truncate(resp.content)}"
            )
        on_progress(100.0)
        return resp.content

    def virus_scan(
        self,
        req: VirusScanRequest,
        request_options: RequestOptions | None = None,
    ) -> VirusScanResponse:
        return post_poll_sync(
            self._t, "/data/virus_scan", req, "/data/virus_scan/%s", VirusScanResponse, request_options
        )

    def mime_type(
        self,
        req: DataMediaTypeRequest,
        request_options: RequestOptions | None = None,
    ) -> DataMediaTypeResponse:
        return post_poll_sync(
            self._t, "/data/mime_type", req, "/data/mime_type/%s", DataMediaTypeResponse, request_options
        )

    def create_download_pdf(self, req: DataDownloadPdfRequest) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = self._t.post_json("/data/download/pdf", body, DataDownloadPdfResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    def download_pdf(
        self,
        req: DataDownloadPdfRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = self._t.post_json("/data/download/pdf", _strip_use_proxy(req), DataDownloadPdfResponse)
        return self._download_get(meta.url, meta.headers, on_progress)

    def create_download_jpeg(self, req: DataDownloadJpegRequest) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = self._t.post_json("/data/download/jpeg", body, DataDownloadJpegResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    def download_jpeg(
        self,
        req: DataDownloadJpegRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = self._t.post_json("/data/download/jpeg", _strip_use_proxy(req), DataDownloadJpegResponse)
        return self._download_get(meta.url, meta.headers, on_progress)

    def create_download_png(self, req: DataDownloadPngRequest) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = self._t.post_json("/data/download/png", body, DataDownloadPngResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    def download_png(
        self,
        req: DataDownloadPngRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = self._t.post_json("/data/download/png", _strip_use_proxy(req), DataDownloadPngResponse)
        return self._download_get(meta.url, meta.headers, on_progress)

    def create_download_odt(self, req: DataDownloadOdtRequest) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = self._t.post_json("/data/download/odt", body, DataDownloadOdtResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    def download_odt(
        self,
        req: DataDownloadOdtRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = self._t.post_json("/data/download/odt", _strip_use_proxy(req), DataDownloadOdtResponse)
        return self._download_get(meta.url, meta.headers, on_progress)

    def create_download_unvalidated(
        self, req: DataDownloadUnvalidatedRequest
    ) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = self._t.post_json(
            "/data/download/unvalidated", body, DataDownloadUnvalidatedResponse
        )
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    def download_unvalidated(
        self,
        req: DataDownloadUnvalidatedRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = self._t.post_json(
            "/data/download/unvalidated", _strip_use_proxy(req), DataDownloadUnvalidatedResponse
        )
        return self._download_get(meta.url, meta.headers, on_progress)

    def download_mp4(
        self,
        req: DataDownloadMp4Request,
        on_progress: Callable[[float], None] | None = None,
        request_options: RequestOptions | None = None,
    ) -> bytes:
        task = self._t.post_json("/data/download/mp4", _strip_use_proxy(req), TaskCreatedResponse, request_options)
        meta = self._t.poll_result(
            job_poll_path("/data/download/mp4/%s", task.job_id),
            DataDownloadMp4Response,
            request_options,
        )
        return self._download_get(meta.url, meta.headers, on_progress)

    def download_mp3(
        self,
        req: DataDownloadMp3Request,
        on_progress: Callable[[float], None] | None = None,
        request_options: RequestOptions | None = None,
    ) -> bytes:
        task = self._t.post_json("/data/download/mp3", _strip_use_proxy(req), TaskCreatedResponse, request_options)
        meta = self._t.poll_result(
            job_poll_path("/data/download/mp3/%s", task.job_id),
            DataDownloadMp3Response,
            request_options,
        )
        return self._download_get(meta.url, meta.headers, on_progress)

    def download_wav(
        self,
        req: DataDownloadWavRequest,
        on_progress: Callable[[float], None] | None = None,
        request_options: RequestOptions | None = None,
    ) -> bytes:
        task = self._t.post_json("/data/download/wav", _strip_use_proxy(req), TaskCreatedResponse, request_options)
        meta = self._t.poll_result(
            job_poll_path("/data/download/wav/%s", task.job_id),
            DataDownloadWavResponse,
            request_options,
        )
        return self._download_get(meta.url, meta.headers, on_progress)

    def download_flac(
        self,
        req: DataDownloadFlacRequest,
        on_progress: Callable[[float], None] | None = None,
        request_options: RequestOptions | None = None,
    ) -> bytes:
        task = self._t.post_json("/data/download/flac", _strip_use_proxy(req), TaskCreatedResponse, request_options)
        meta = self._t.poll_result(
            job_poll_path("/data/download/flac/%s", task.job_id),
            DataDownloadFlacResponse,
            request_options,
        )
        return self._download_get(meta.url, meta.headers, on_progress)

    def create_download_docling(
        self, req: DataDownloadDoclingRequest
    ) -> CreateDownloadProxyResult:
        """Experimental: may change in any release."""
        body = req.model_copy(update={"use_proxy": True})
        meta = self._t.post_json("/data/download/docling", body, DataDownloadDoclingResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    def download_docling(
        self,
        req: DataDownloadDoclingRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        """Download the result of `document.to_docling()`.

        Experimental: may change in any release.
        """
        meta = self._t.post_json(
            "/data/download/docling", _strip_use_proxy(req), DataDownloadDoclingResponse
        )
        return self._download_get(meta.url, meta.headers, on_progress)

    def create_download_markdown(
        self, req: DataDownloadMarkdownRequest
    ) -> CreateDownloadProxyResult:
        """Experimental: may change in any release."""
        body = req.model_copy(update={"use_proxy": True})
        meta = self._t.post_json("/data/download/markdown", body, DataDownloadMarkdownResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    def download_markdown(
        self,
        req: DataDownloadMarkdownRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        """Download the result of `document.to_markdown()`.

        Experimental: may change in any release.
        """
        meta = self._t.post_json(
            "/data/download/markdown", _strip_use_proxy(req), DataDownloadMarkdownResponse
        )
        return self._download_get(meta.url, meta.headers, on_progress)

    def create_download_text(
        self, req: DataDownloadTextRequest
    ) -> CreateDownloadProxyResult:
        """Experimental: may change in any release."""
        body = req.model_copy(update={"use_proxy": True})
        meta = self._t.post_json("/data/download/text", body, DataDownloadTextResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    def download_text(
        self,
        req: DataDownloadTextRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        """Download the result of `document.to_text()`.

        Experimental: may change in any release.
        """
        meta = self._t.post_json(
            "/data/download/text", _strip_use_proxy(req), DataDownloadTextResponse
        )
        return self._download_get(meta.url, meta.headers, on_progress)


class AsyncDataEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create_upload(self, req: DataUploadRequest) -> CreateUploadResult:
        body = req.model_copy(update={"use_proxy": True})
        resp = await self._t.post_json("/data/upload", body, DataUploadResponse)
        return CreateUploadResult(
            proxy_url=_require_proxy_url(resp.proxy_url, "upload"),
            unvalidated_file_handle=resp.unvalidated_file_handle,
        )

    async def upload(
        self,
        file: str | PathLike[str] | BinaryIO,
        *,
        name: str | None = None,
        size: int | None = None,
        on_progress: Callable[[float], None] | None = None,
    ) -> DataUploadResponse:
        on_progress = on_progress or _noop_progress
        file_name, file_size, stream, owns_stream = resolve_upload_source(file, name, size)
        try:
            req = DataUploadRequest(size=file_size, name=file_name or None)
            resp = await self._t.post_json("/data/upload", req, DataUploadResponse)
            data = dict(resp.post_header)
            fn = file_name or "upload"
            files = {"file": (fn, stream)}
            http_resp = await self._t.client.post(
                resp.post_url,
                data=data,
                files=files,
                timeout=_httpx_timeout(self._t.default_timeout_ms),
            )
            if http_resp.status_code < 200 or http_resp.status_code >= 300:
                raise TransferError(
                    f"S3 upload failed: {http_resp.status_code} {truncate(http_resp.content)}"
                )
            on_progress(100.0)
            return resp
        finally:
            if owns_stream:
                stream.close()

    async def _download_get(
        self,
        url: str,
        headers: dict[str, str],
        on_progress: Callable[[float], None] | None,
    ) -> bytes:
        on_progress = on_progress or _noop_progress
        resp = await self._t.client.get(
            url,
            headers=headers,
            timeout=_httpx_timeout(self._t.default_timeout_ms),
        )
        if resp.status_code < 200 or resp.status_code >= 300:
            raise TransferError(
                f"download failed: {resp.status_code} {truncate(resp.content)}"
            )
        on_progress(100.0)
        return resp.content

    async def virus_scan(
        self,
        req: VirusScanRequest,
        request_options: RequestOptions | None = None,
    ) -> VirusScanResponse:
        return await post_poll_async(
            self._t, "/data/virus_scan", req, "/data/virus_scan/%s", VirusScanResponse, request_options
        )

    async def mime_type(
        self,
        req: DataMediaTypeRequest,
        request_options: RequestOptions | None = None,
    ) -> DataMediaTypeResponse:
        return await post_poll_async(
            self._t, "/data/mime_type", req, "/data/mime_type/%s", DataMediaTypeResponse, request_options
        )

    async def create_download_pdf(self, req: DataDownloadPdfRequest) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = await self._t.post_json("/data/download/pdf", body, DataDownloadPdfResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    async def download_pdf(
        self,
        req: DataDownloadPdfRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = await self._t.post_json(
            "/data/download/pdf", _strip_use_proxy(req), DataDownloadPdfResponse
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def create_download_jpeg(self, req: DataDownloadJpegRequest) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = await self._t.post_json("/data/download/jpeg", body, DataDownloadJpegResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    async def download_jpeg(
        self,
        req: DataDownloadJpegRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = await self._t.post_json(
            "/data/download/jpeg", _strip_use_proxy(req), DataDownloadJpegResponse
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def create_download_png(self, req: DataDownloadPngRequest) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = await self._t.post_json("/data/download/png", body, DataDownloadPngResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    async def download_png(
        self,
        req: DataDownloadPngRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = await self._t.post_json(
            "/data/download/png", _strip_use_proxy(req), DataDownloadPngResponse
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def create_download_odt(self, req: DataDownloadOdtRequest) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = await self._t.post_json("/data/download/odt", body, DataDownloadOdtResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    async def download_odt(
        self,
        req: DataDownloadOdtRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = await self._t.post_json(
            "/data/download/odt", _strip_use_proxy(req), DataDownloadOdtResponse
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def create_download_unvalidated(
        self, req: DataDownloadUnvalidatedRequest
    ) -> CreateDownloadProxyResult:
        body = req.model_copy(update={"use_proxy": True})
        meta = await self._t.post_json(
            "/data/download/unvalidated", body, DataDownloadUnvalidatedResponse
        )
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    async def download_unvalidated(
        self,
        req: DataDownloadUnvalidatedRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        meta = await self._t.post_json(
            "/data/download/unvalidated",
            _strip_use_proxy(req),
            DataDownloadUnvalidatedResponse,
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def download_mp4(
        self,
        req: DataDownloadMp4Request,
        on_progress: Callable[[float], None] | None = None,
        request_options: RequestOptions | None = None,
    ) -> bytes:
        task = await self._t.post_json(
            "/data/download/mp4", _strip_use_proxy(req), TaskCreatedResponse, request_options
        )
        meta = await self._t.poll_result(
            job_poll_path("/data/download/mp4/%s", task.job_id),
            DataDownloadMp4Response,
            request_options,
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def download_mp3(
        self,
        req: DataDownloadMp3Request,
        on_progress: Callable[[float], None] | None = None,
        request_options: RequestOptions | None = None,
    ) -> bytes:
        task = await self._t.post_json(
            "/data/download/mp3", _strip_use_proxy(req), TaskCreatedResponse, request_options
        )
        meta = await self._t.poll_result(
            job_poll_path("/data/download/mp3/%s", task.job_id),
            DataDownloadMp3Response,
            request_options,
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def download_wav(
        self,
        req: DataDownloadWavRequest,
        on_progress: Callable[[float], None] | None = None,
        request_options: RequestOptions | None = None,
    ) -> bytes:
        task = await self._t.post_json(
            "/data/download/wav", _strip_use_proxy(req), TaskCreatedResponse, request_options
        )
        meta = await self._t.poll_result(
            job_poll_path("/data/download/wav/%s", task.job_id),
            DataDownloadWavResponse,
            request_options,
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def download_flac(
        self,
        req: DataDownloadFlacRequest,
        on_progress: Callable[[float], None] | None = None,
        request_options: RequestOptions | None = None,
    ) -> bytes:
        task = await self._t.post_json(
            "/data/download/flac", _strip_use_proxy(req), TaskCreatedResponse, request_options
        )
        meta = await self._t.poll_result(
            job_poll_path("/data/download/flac/%s", task.job_id),
            DataDownloadFlacResponse,
            request_options,
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def create_download_docling(
        self, req: DataDownloadDoclingRequest
    ) -> CreateDownloadProxyResult:
        """Experimental: may change in any release."""
        body = req.model_copy(update={"use_proxy": True})
        meta = await self._t.post_json("/data/download/docling", body, DataDownloadDoclingResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    async def download_docling(
        self,
        req: DataDownloadDoclingRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        """Download the result of `document.to_docling()`.

        Experimental: may change in any release.
        """
        meta = await self._t.post_json(
            "/data/download/docling", _strip_use_proxy(req), DataDownloadDoclingResponse
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def create_download_markdown(
        self, req: DataDownloadMarkdownRequest
    ) -> CreateDownloadProxyResult:
        """Experimental: may change in any release."""
        body = req.model_copy(update={"use_proxy": True})
        meta = await self._t.post_json("/data/download/markdown", body, DataDownloadMarkdownResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    async def download_markdown(
        self,
        req: DataDownloadMarkdownRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        """Download the result of `document.to_markdown()`.

        Experimental: may change in any release.
        """
        meta = await self._t.post_json(
            "/data/download/markdown", _strip_use_proxy(req), DataDownloadMarkdownResponse
        )
        return await self._download_get(meta.url, meta.headers, on_progress)

    async def create_download_text(
        self, req: DataDownloadTextRequest
    ) -> CreateDownloadProxyResult:
        """Experimental: may change in any release."""
        body = req.model_copy(update={"use_proxy": True})
        meta = await self._t.post_json("/data/download/text", body, DataDownloadTextResponse)
        return CreateDownloadProxyResult(proxy_url=_require_proxy_url(meta.proxy_url, "download"))

    async def download_text(
        self,
        req: DataDownloadTextRequest,
        on_progress: Callable[[float], None] | None = None,
    ) -> bytes:
        """Download the result of `document.to_text()`.

        Experimental: may change in any release.
        """
        meta = await self._t.post_json(
            "/data/download/text", _strip_use_proxy(req), DataDownloadTextResponse
        )
        return await self._download_get(meta.url, meta.headers, on_progress)
