from __future__ import annotations

from maradocs.ep_helpers import post_poll_async, post_poll_sync
from maradocs.models.img import (
    ImgExtractQuadrilateralRequest,
    ImgExtractQuadrilateralResponse,
    ImgFindDocumentsRequest,
    ImgFindDocumentsResponse,
    ImgImproveContrastRequest,
    ImgImproveContrastResponse,
    ImgOcrToPdfRequest,
    ImgOcrToPdfResponse,
    ImgOrientationRequest,
    ImgOrientationResponse,
    ImgRotateRequest,
    ImgRotateResponse,
    ImgThumbnailRequest,
    ImgThumbnailResponse,
    ImgToDocumentRequest,
    ImgToDocumentResponse,
    ImgToJpegRequest,
    ImgToJpegResponse,
    ImgToPdfRequest,
    ImgToPdfResponse,
    ImgToPngRequest,
    ImgToPngResponse,
    ImgValidateRequest,
    ImgValidateResponse,
)
from maradocs.request_options import RequestOptions
from maradocs.transport import AsyncTransport, SyncTransport


class ImgEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def validate(
        self, req: ImgValidateRequest, request_options: RequestOptions | None = None
    ) -> ImgValidateResponse:
        return post_poll_sync(
            self._t, "/img/validate", req, "/img/validate/%s", ImgValidateResponse, request_options
        )

    def thumbnail(
        self, req: ImgThumbnailRequest, request_options: RequestOptions | None = None
    ) -> ImgThumbnailResponse:
        return post_poll_sync(
            self._t, "/img/thumbnail", req, "/img/thumbnail/%s", ImgThumbnailResponse, request_options
        )

    def find_documents(
        self, req: ImgFindDocumentsRequest, request_options: RequestOptions | None = None
    ) -> ImgFindDocumentsResponse:
        return post_poll_sync(
            self._t,
            "/img/find/documents",
            req,
            "/img/find/documents/%s",
            ImgFindDocumentsResponse,
            request_options,
        )

    def orientation(
        self, req: ImgOrientationRequest, request_options: RequestOptions | None = None
    ) -> ImgOrientationResponse:
        return post_poll_sync(
            self._t, "/img/orientation", req, "/img/orientation/%s", ImgOrientationResponse, request_options
        )

    def extract_quadrilateral(
        self,
        req: ImgExtractQuadrilateralRequest,
        request_options: RequestOptions | None = None,
    ) -> ImgExtractQuadrilateralResponse:
        return post_poll_sync(
            self._t,
            "/img/extract/quadrilateral",
            req,
            "/img/extract/quadrilateral/%s",
            ImgExtractQuadrilateralResponse,
            request_options,
        )

    def rotate(
        self, req: ImgRotateRequest, request_options: RequestOptions | None = None
    ) -> ImgRotateResponse:
        return post_poll_sync(
            self._t, "/img/rotate", req, "/img/rotate/%s", ImgRotateResponse, request_options
        )

    def improve_contrast(
        self, req: ImgImproveContrastRequest, request_options: RequestOptions | None = None
    ) -> ImgImproveContrastResponse:
        return post_poll_sync(
            self._t,
            "/img/improve-contrast",
            req,
            "/img/improve-contrast/%s",
            ImgImproveContrastResponse,
            request_options,
        )

    def to_jpeg(
        self, req: ImgToJpegRequest, request_options: RequestOptions | None = None
    ) -> ImgToJpegResponse:
        return post_poll_sync(
            self._t, "/img/to/jpeg", req, "/img/to/jpeg/%s", ImgToJpegResponse, request_options
        )

    def to_png(
        self, req: ImgToPngRequest, request_options: RequestOptions | None = None
    ) -> ImgToPngResponse:
        return post_poll_sync(
            self._t, "/img/to/png", req, "/img/to/png/%s", ImgToPngResponse, request_options
        )

    def to_pdf(
        self, req: ImgToPdfRequest, request_options: RequestOptions | None = None
    ) -> ImgToPdfResponse:
        return post_poll_sync(
            self._t, "/img/to/pdf", req, "/img/to/pdf/%s", ImgToPdfResponse, request_options
        )

    def ocr_to_pdf(
        self, req: ImgOcrToPdfRequest, request_options: RequestOptions | None = None
    ) -> ImgOcrToPdfResponse:
        return post_poll_sync(
            self._t, "/img/ocr/to/pdf", req, "/img/ocr/to/pdf/%s", ImgOcrToPdfResponse, request_options
        )

    def to_document(
        self, req: ImgToDocumentRequest, request_options: RequestOptions | None = None
    ) -> ImgToDocumentResponse:
        """Convert an image to a structured document (OCR, layout, tables).

        Export it with `document.to_markdown()`, `to_text()` or `to_docling()`.
        The image must be upright, otherwise the reading order can be wrong, without a warning. If
        the orientation is unknown, call `img.orientation()` first and convert its
        `rotated_img_handle`.

        Experimental: may change in any release.
        """
        return post_poll_sync(
            self._t,
            "/img/to/document",
            req,
            "/img/to/document/%s",
            ImgToDocumentResponse,
            request_options,
        )


class AsyncImgEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def validate(
        self, req: ImgValidateRequest, request_options: RequestOptions | None = None
    ) -> ImgValidateResponse:
        return await post_poll_async(
            self._t, "/img/validate", req, "/img/validate/%s", ImgValidateResponse, request_options
        )

    async def thumbnail(
        self, req: ImgThumbnailRequest, request_options: RequestOptions | None = None
    ) -> ImgThumbnailResponse:
        return await post_poll_async(
            self._t, "/img/thumbnail", req, "/img/thumbnail/%s", ImgThumbnailResponse, request_options
        )

    async def find_documents(
        self, req: ImgFindDocumentsRequest, request_options: RequestOptions | None = None
    ) -> ImgFindDocumentsResponse:
        return await post_poll_async(
            self._t,
            "/img/find/documents",
            req,
            "/img/find/documents/%s",
            ImgFindDocumentsResponse,
            request_options,
        )

    async def orientation(
        self, req: ImgOrientationRequest, request_options: RequestOptions | None = None
    ) -> ImgOrientationResponse:
        return await post_poll_async(
            self._t, "/img/orientation", req, "/img/orientation/%s", ImgOrientationResponse, request_options
        )

    async def extract_quadrilateral(
        self,
        req: ImgExtractQuadrilateralRequest,
        request_options: RequestOptions | None = None,
    ) -> ImgExtractQuadrilateralResponse:
        return await post_poll_async(
            self._t,
            "/img/extract/quadrilateral",
            req,
            "/img/extract/quadrilateral/%s",
            ImgExtractQuadrilateralResponse,
            request_options,
        )

    async def rotate(
        self, req: ImgRotateRequest, request_options: RequestOptions | None = None
    ) -> ImgRotateResponse:
        return await post_poll_async(
            self._t, "/img/rotate", req, "/img/rotate/%s", ImgRotateResponse, request_options
        )

    async def improve_contrast(
        self, req: ImgImproveContrastRequest, request_options: RequestOptions | None = None
    ) -> ImgImproveContrastResponse:
        return await post_poll_async(
            self._t,
            "/img/improve-contrast",
            req,
            "/img/improve-contrast/%s",
            ImgImproveContrastResponse,
            request_options,
        )

    async def to_jpeg(
        self, req: ImgToJpegRequest, request_options: RequestOptions | None = None
    ) -> ImgToJpegResponse:
        return await post_poll_async(
            self._t, "/img/to/jpeg", req, "/img/to/jpeg/%s", ImgToJpegResponse, request_options
        )

    async def to_png(
        self, req: ImgToPngRequest, request_options: RequestOptions | None = None
    ) -> ImgToPngResponse:
        return await post_poll_async(
            self._t, "/img/to/png", req, "/img/to/png/%s", ImgToPngResponse, request_options
        )

    async def to_pdf(
        self, req: ImgToPdfRequest, request_options: RequestOptions | None = None
    ) -> ImgToPdfResponse:
        return await post_poll_async(
            self._t, "/img/to/pdf", req, "/img/to/pdf/%s", ImgToPdfResponse, request_options
        )

    async def ocr_to_pdf(
        self, req: ImgOcrToPdfRequest, request_options: RequestOptions | None = None
    ) -> ImgOcrToPdfResponse:
        return await post_poll_async(
            self._t, "/img/ocr/to/pdf", req, "/img/ocr/to/pdf/%s", ImgOcrToPdfResponse, request_options
        )

    async def to_document(
        self, req: ImgToDocumentRequest, request_options: RequestOptions | None = None
    ) -> ImgToDocumentResponse:
        """Convert an image to a structured document (OCR, layout, tables).

        Export it with `document.to_markdown()`, `to_text()` or `to_docling()`.
        The image must be upright, otherwise the reading order can be wrong, without a warning. If
        the orientation is unknown, call `img.orientation()` first and convert its
        `rotated_img_handle`.

        Experimental: may change in any release.
        """
        return await post_poll_async(
            self._t,
            "/img/to/document",
            req,
            "/img/to/document/%s",
            ImgToDocumentResponse,
            request_options,
        )
