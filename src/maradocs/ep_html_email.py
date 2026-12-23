from __future__ import annotations

from maradocs.ep_helpers import post_poll_async, post_poll_sync
from maradocs.models.email import (
    EmailToDocumentRequest,
    EmailToDocumentResponse,
    EmailToHtmlRequest,
    EmailToHtmlResponse,
    EmailToPdfRequest,
    EmailToPdfResponse,
    EmailValidateRequest,
    EmailValidateResponse,
)
from maradocs.models.html import (
    HtmlToPdfRequest,
    HtmlToPdfResponse,
    HtmlValidateRequest,
    HtmlValidateResponse,
)
from maradocs.request_options import RequestOptions
from maradocs.transport import AsyncTransport, SyncTransport


class HtmlEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def validate(
        self, req: HtmlValidateRequest, request_options: RequestOptions | None = None
    ) -> HtmlValidateResponse:
        return post_poll_sync(
            self._t, "/html/validate", req, "/html/validate/%s", HtmlValidateResponse, request_options
        )

    def to_pdf(
        self, req: HtmlToPdfRequest, request_options: RequestOptions | None = None
    ) -> HtmlToPdfResponse:
        return post_poll_sync(
            self._t, "/html/to/pdf", req, "/html/to/pdf/%s", HtmlToPdfResponse, request_options
        )


class AsyncHtmlEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def validate(
        self, req: HtmlValidateRequest, request_options: RequestOptions | None = None
    ) -> HtmlValidateResponse:
        return await post_poll_async(
            self._t, "/html/validate", req, "/html/validate/%s", HtmlValidateResponse, request_options
        )

    async def to_pdf(
        self, req: HtmlToPdfRequest, request_options: RequestOptions | None = None
    ) -> HtmlToPdfResponse:
        return await post_poll_async(
            self._t, "/html/to/pdf", req, "/html/to/pdf/%s", HtmlToPdfResponse, request_options
        )


class EmailEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def validate(
        self, req: EmailValidateRequest, request_options: RequestOptions | None = None
    ) -> EmailValidateResponse:
        return post_poll_sync(
            self._t, "/email/validate", req, "/email/validate/%s", EmailValidateResponse, request_options
        )

    def to_html(
        self, req: EmailToHtmlRequest, request_options: RequestOptions | None = None
    ) -> EmailToHtmlResponse:
        return post_poll_sync(
            self._t, "/email/to/html", req, "/email/to/html/%s", EmailToHtmlResponse, request_options
        )

    def to_pdf(
        self, req: EmailToPdfRequest, request_options: RequestOptions | None = None
    ) -> EmailToPdfResponse:
        return post_poll_sync(
            self._t, "/email/to/pdf", req, "/email/to/pdf/%s", EmailToPdfResponse, request_options
        )

    def to_document(
        self, req: EmailToDocumentRequest, request_options: RequestOptions | None = None
    ) -> EmailToDocumentResponse:
        """Convert an email (headers and body) to a structured document.

        PDF, image and email attachments become documents of their own (`attachments`), attached
        emails up to depth 3. Export it with `document.to_markdown()`, `to_text()` or `to_docling()`.
        At most 600 pages. More than 20 pages run one request at a time and can wait for others to
        finish: allow for well over 15 minutes.
        Attachments that could not be read are counted in `not_converted` and refunded.
        The document can contain text that is not visible in the source (white, tiny or clipped).
        Treat it as untrusted input, especially when you pass it to an LLM.
        Attached pages and images must be upright, otherwise their reading order can be wrong,
        without a warning. If the orientation is unknown, set `attachments` to False and convert
        them separately, after `pdf.orientation()` or `img.orientation()`.

        Experimental: may change in any release.
        """
        return post_poll_sync(
            self._t,
            "/email/to/document",
            req,
            "/email/to/document/%s",
            EmailToDocumentResponse,
            request_options,
        )


class AsyncEmailEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def validate(
        self, req: EmailValidateRequest, request_options: RequestOptions | None = None
    ) -> EmailValidateResponse:
        return await post_poll_async(
            self._t, "/email/validate", req, "/email/validate/%s", EmailValidateResponse, request_options
        )

    async def to_html(
        self, req: EmailToHtmlRequest, request_options: RequestOptions | None = None
    ) -> EmailToHtmlResponse:
        return await post_poll_async(
            self._t, "/email/to/html", req, "/email/to/html/%s", EmailToHtmlResponse, request_options
        )

    async def to_pdf(
        self, req: EmailToPdfRequest, request_options: RequestOptions | None = None
    ) -> EmailToPdfResponse:
        return await post_poll_async(
            self._t, "/email/to/pdf", req, "/email/to/pdf/%s", EmailToPdfResponse, request_options
        )

    async def to_document(
        self, req: EmailToDocumentRequest, request_options: RequestOptions | None = None
    ) -> EmailToDocumentResponse:
        """Convert an email (headers and body) to a structured document.

        PDF, image and email attachments become documents of their own (`attachments`), attached
        emails up to depth 3. Export it with `document.to_markdown()`, `to_text()` or `to_docling()`.
        At most 600 pages. More than 20 pages run one request at a time and can wait for others to
        finish: allow for well over 15 minutes.
        Attachments that could not be read are counted in `not_converted` and refunded.
        The document can contain text that is not visible in the source (white, tiny or clipped).
        Treat it as untrusted input, especially when you pass it to an LLM.
        Attached pages and images must be upright, otherwise their reading order can be wrong,
        without a warning. If the orientation is unknown, set `attachments` to False and convert
        them separately, after `pdf.orientation()` or `img.orientation()`.

        Experimental: may change in any release.
        """
        return await post_poll_async(
            self._t,
            "/email/to/document",
            req,
            "/email/to/document/%s",
            EmailToDocumentResponse,
            request_options,
        )
