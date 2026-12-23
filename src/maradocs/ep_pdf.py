from __future__ import annotations

from maradocs.ep_helpers import post_poll_async, post_poll_sync
from maradocs.models.pdf import (
    PdfComposeRequest,
    PdfComposeResponse,
    PdfOcrToPdfRequest,
    PdfOcrToPdfResponse,
    PdfOptimizeRequest,
    PdfOptimizeResponse,
    PdfOrientationRequest,
    PdfOrientationResponse,
    PdfRotateRequest,
    PdfRotateResponse,
    PdfToDocumentRequest,
    PdfToDocumentResponse,
    PdfToImgRequest,
    PdfToImgResponse,
    PdfValidateRequest,
    PdfValidateResponse,
)
from maradocs.request_options import RequestOptions
from maradocs.transport import AsyncTransport, SyncTransport


class PdfEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def validate(
        self, req: PdfValidateRequest, request_options: RequestOptions | None = None
    ) -> PdfValidateResponse:
        return post_poll_sync(
            self._t, "/pdf/validate", req, "/pdf/validate/%s", PdfValidateResponse, request_options
        )

    def compose(
        self, req: PdfComposeRequest, request_options: RequestOptions | None = None
    ) -> PdfComposeResponse:
        return post_poll_sync(
            self._t, "/pdf/compose", req, "/pdf/compose/%s", PdfComposeResponse, request_options
        )

    def optimize(
        self, req: PdfOptimizeRequest, request_options: RequestOptions | None = None
    ) -> PdfOptimizeResponse:
        return post_poll_sync(
            self._t, "/pdf/optimize", req, "/pdf/optimize/%s", PdfOptimizeResponse, request_options
        )

    def rotate(
        self, req: PdfRotateRequest, request_options: RequestOptions | None = None
    ) -> PdfRotateResponse:
        return post_poll_sync(
            self._t, "/pdf/rotate", req, "/pdf/rotate/%s", PdfRotateResponse, request_options
        )

    def to_img(
        self, req: PdfToImgRequest, request_options: RequestOptions | None = None
    ) -> PdfToImgResponse:
        return post_poll_sync(
            self._t, "/pdf/to/img", req, "/pdf/to/img/%s", PdfToImgResponse, request_options
        )

    def orientation(
        self, req: PdfOrientationRequest, request_options: RequestOptions | None = None
    ) -> PdfOrientationResponse:
        return post_poll_sync(
            self._t, "/pdf/orientation", req, "/pdf/orientation/%s", PdfOrientationResponse, request_options
        )

    def ocr_to_pdf(
        self, req: PdfOcrToPdfRequest, request_options: RequestOptions | None = None
    ) -> PdfOcrToPdfResponse:
        return post_poll_sync(
            self._t, "/pdf/ocr/pdf", req, "/pdf/ocr/pdf/%s", PdfOcrToPdfResponse, request_options
        )

    def to_document(
        self, req: PdfToDocumentRequest, request_options: RequestOptions | None = None
    ) -> PdfToDocumentResponse:
        """Convert a PDF to a structured document (text, layout, tables; OCR for images and scans).

        Export it with `document.to_markdown()`, `to_text()` or `to_docling()`.
        At most 600 pages. More than 20 pages run one request at a time and can wait for others to
        finish: allow for well over 15 minutes.
        The document can contain text that is not visible in the source (white, tiny or clipped).
        Treat it as untrusted input, especially when you pass it to an LLM.
        Pages must be upright, otherwise the reading order can be wrong, without a warning. If the
        orientation is unknown, call `pdf.orientation()` first and convert its `rotated_pdf_handle`.

        Experimental: may change in any release.
        """
        return post_poll_sync(
            self._t,
            "/pdf/to/document",
            req,
            "/pdf/to/document/%s",
            PdfToDocumentResponse,
            request_options,
        )


class AsyncPdfEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def validate(
        self, req: PdfValidateRequest, request_options: RequestOptions | None = None
    ) -> PdfValidateResponse:
        return await post_poll_async(
            self._t, "/pdf/validate", req, "/pdf/validate/%s", PdfValidateResponse, request_options
        )

    async def compose(
        self, req: PdfComposeRequest, request_options: RequestOptions | None = None
    ) -> PdfComposeResponse:
        return await post_poll_async(
            self._t, "/pdf/compose", req, "/pdf/compose/%s", PdfComposeResponse, request_options
        )

    async def optimize(
        self, req: PdfOptimizeRequest, request_options: RequestOptions | None = None
    ) -> PdfOptimizeResponse:
        return await post_poll_async(
            self._t, "/pdf/optimize", req, "/pdf/optimize/%s", PdfOptimizeResponse, request_options
        )

    async def rotate(
        self, req: PdfRotateRequest, request_options: RequestOptions | None = None
    ) -> PdfRotateResponse:
        return await post_poll_async(
            self._t, "/pdf/rotate", req, "/pdf/rotate/%s", PdfRotateResponse, request_options
        )

    async def to_img(
        self, req: PdfToImgRequest, request_options: RequestOptions | None = None
    ) -> PdfToImgResponse:
        return await post_poll_async(
            self._t, "/pdf/to/img", req, "/pdf/to/img/%s", PdfToImgResponse, request_options
        )

    async def orientation(
        self, req: PdfOrientationRequest, request_options: RequestOptions | None = None
    ) -> PdfOrientationResponse:
        return await post_poll_async(
            self._t, "/pdf/orientation", req, "/pdf/orientation/%s", PdfOrientationResponse, request_options
        )

    async def ocr_to_pdf(
        self, req: PdfOcrToPdfRequest, request_options: RequestOptions | None = None
    ) -> PdfOcrToPdfResponse:
        return await post_poll_async(
            self._t, "/pdf/ocr/pdf", req, "/pdf/ocr/pdf/%s", PdfOcrToPdfResponse, request_options
        )

    async def to_document(
        self, req: PdfToDocumentRequest, request_options: RequestOptions | None = None
    ) -> PdfToDocumentResponse:
        """Convert a PDF to a structured document (text, layout, tables; OCR for images and scans).

        Export it with `document.to_markdown()`, `to_text()` or `to_docling()`.
        At most 600 pages. More than 20 pages run one request at a time and can wait for others to
        finish: allow for well over 15 minutes.
        The document can contain text that is not visible in the source (white, tiny or clipped).
        Treat it as untrusted input, especially when you pass it to an LLM.
        Pages must be upright, otherwise the reading order can be wrong, without a warning. If the
        orientation is unknown, call `pdf.orientation()` first and convert its `rotated_pdf_handle`.

        Experimental: may change in any release.
        """
        return await post_poll_async(
            self._t,
            "/pdf/to/document",
            req,
            "/pdf/to/document/%s",
            PdfToDocumentResponse,
            request_options,
        )
