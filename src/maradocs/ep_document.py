from __future__ import annotations

from maradocs.ep_helpers import post_poll_async, post_poll_sync
from maradocs.models.document import (
    DocumentToDoclingRequest,
    DocumentToDoclingResponse,
    DocumentToMarkdownRequest,
    DocumentToMarkdownResponse,
    DocumentToTextRequest,
    DocumentToTextResponse,
)
from maradocs.request_options import RequestOptions
from maradocs.transport import AsyncTransport, SyncTransport


class DocumentEp:
    """Exports of a structured document from `to_document()` of `pdf`, `img` or `email`.

    The exports can contain text that is not visible in the source (white, tiny or clipped).
    Treat them as untrusted input, especially when you pass them to an LLM.

    Experimental: may change in any release.
    """

    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def to_docling(
        self, req: DocumentToDoclingRequest, request_options: RequestOptions | None = None
    ) -> DocumentToDoclingResponse:
        """Export as Docling JSON (DoclingDocument). Download it with `data.download_docling()`."""
        return post_poll_sync(
            self._t,
            "/document/to/docling",
            req,
            "/document/to/docling/%s",
            DocumentToDoclingResponse,
            request_options,
        )

    def to_markdown(
        self, req: DocumentToMarkdownRequest, request_options: RequestOptions | None = None
    ) -> DocumentToMarkdownResponse:
        """Export as Markdown. Pictures become `<!-- image -->`. Download it with `data.download_markdown()`."""
        return post_poll_sync(
            self._t,
            "/document/to/markdown",
            req,
            "/document/to/markdown/%s",
            DocumentToMarkdownResponse,
            request_options,
        )

    def to_text(
        self, req: DocumentToTextRequest, request_options: RequestOptions | None = None
    ) -> DocumentToTextResponse:
        """Export as plain text. Download it with `data.download_text()`."""
        return post_poll_sync(
            self._t,
            "/document/to/text",
            req,
            "/document/to/text/%s",
            DocumentToTextResponse,
            request_options,
        )


class AsyncDocumentEp:
    """Exports of a structured document from `to_document()` of `pdf`, `img` or `email`.

    The exports can contain text that is not visible in the source (white, tiny or clipped).
    Treat them as untrusted input, especially when you pass them to an LLM.

    Experimental: may change in any release.
    """

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def to_docling(
        self, req: DocumentToDoclingRequest, request_options: RequestOptions | None = None
    ) -> DocumentToDoclingResponse:
        """Export as Docling JSON (DoclingDocument). Download it with `data.download_docling()`."""
        return await post_poll_async(
            self._t,
            "/document/to/docling",
            req,
            "/document/to/docling/%s",
            DocumentToDoclingResponse,
            request_options,
        )

    async def to_markdown(
        self, req: DocumentToMarkdownRequest, request_options: RequestOptions | None = None
    ) -> DocumentToMarkdownResponse:
        """Export as Markdown. Pictures become `<!-- image -->`. Download it with `data.download_markdown()`."""
        return await post_poll_async(
            self._t,
            "/document/to/markdown",
            req,
            "/document/to/markdown/%s",
            DocumentToMarkdownResponse,
            request_options,
        )

    async def to_text(
        self, req: DocumentToTextRequest, request_options: RequestOptions | None = None
    ) -> DocumentToTextResponse:
        """Export as plain text. Download it with `data.download_text()`."""
        return await post_poll_async(
            self._t,
            "/document/to/text",
            req,
            "/document/to/text/%s",
            DocumentToTextResponse,
            request_options,
        )
