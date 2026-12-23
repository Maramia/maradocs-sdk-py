from __future__ import annotations

from collections.abc import Callable
from os import PathLike
from typing import BinaryIO

from maradocs.ep_data import AsyncDataEp, DataEp
from maradocs.ep_img import AsyncImgEp, ImgEp
from maradocs.ep_pdf import AsyncPdfEp, PdfEp
from maradocs.models.img import (
    ImgExtractQuadrilateralRequest,
    ImgFindDocumentsRequest,
    ImgImproveContrastRequest,
    ImgOcrToPdfRequest,
    ImgOrientationRequest,
    ImgValidateRequest,
    ok_img,
)
from maradocs.models.misc import ImgHandle, OcrImgOptions, OcrPdfOptions, PdfHandle
from maradocs.models.pdf import (
    PdfComposePdf,
    PdfComposeRequest,
    PdfOcrToPdfRequest,
    PdfOptimizeRequest,
    PdfOrientationRequest,
    PdfValidateRequest,
    ok_pdf,
)
from maradocs.request_options import RequestOptions


def _request_options(timeout_ms: int | None) -> RequestOptions | None:
    if timeout_ms is None:
        return None
    return RequestOptions(timeout_ms=timeout_ms)


def _extract_documents(opt: OcrImgOptions) -> bool:
    if opt.extract_document is None:
        return True
    return opt.extract_document


def _orient(opt: OcrImgOptions) -> bool:
    if opt.orient is None:
        return True
    return opt.orient


class Flow:
    def __init__(self, data: DataEp, img: ImgEp, pdf: PdfEp) -> None:
        self._data = data
        self._img = img
        self._pdf = pdf

    def ocr_img(
        self,
        file: str | PathLike[str] | BinaryIO,
        *,
        name: str | None = None,
        size: int | None = None,
        options: OcrImgOptions | None = None,
        on_progress: Callable[[float], None] | None = None,
    ) -> PdfHandle:
        opt = options or OcrImgOptions()
        uploaded = self._data.upload(file, name=name, size=size, on_progress=on_progress)
        valid = self._img.validate(
            ImgValidateRequest(unvalidated_file_handle=uploaded.unvalidated_file_handle),
            _request_options(opt.timeout_ms),
        )
        return self.ocr_img_handle(ok_img(valid), opt)

    def ocr_img_handle(self, img_handle: ImgHandle, options: OcrImgOptions | None = None) -> PdfHandle:
        opt = options or OcrImgOptions()
        ro = _request_options(opt.timeout_ms)
        img_handles: list[ImgHandle] = []
        if _extract_documents(opt):
            docs = self._img.find_documents(ImgFindDocumentsRequest(img_handle=img_handle), ro)
            for doc in docs.documents:
                ex = self._img.extract_quadrilateral(
                    ImgExtractQuadrilateralRequest(
                        img_handle=img_handle, quadrilateral=doc.quadrilateral
                    ),
                    ro,
                )
                img_handles.append(ex.img_handle)
        if not img_handles:
            if _orient(opt):
                oriented = self._img.orientation(ImgOrientationRequest(img_handle=img_handle), ro)
                if oriented.orientation != 0:
                    img_handle = oriented.rotated_img_handle
            img_handles = [img_handle]
        else:
            for i, handle in enumerate(img_handles):
                if _orient(opt):
                    oriented = self._img.orientation(
                        ImgOrientationRequest(img_handle=handle, doc_type="document"), ro
                    )
                    img_handles[i] = oriented.rotated_img_handle
                enhanced = self._img.improve_contrast(
                    ImgImproveContrastRequest(img_handle=img_handles[i]), ro
                )
                img_handles[i] = enhanced.img_handle
        pdf_handles: list[PdfHandle] = []
        for handle in img_handles:
            ocrp = self._img.ocr_to_pdf(
                ImgOcrToPdfRequest(img_handle=handle, options=opt.pdf_options), ro
            )
            pdf_handles.append(ocrp.pdf_handle)
        combined = self._pdf.compose(
            PdfComposeRequest(pdfs=[PdfComposePdf(pdf_handle=ph) for ph in pdf_handles]), ro
        )
        # Each image is already a searchable PDF; a second OCR would duplicate the text layer.
        optimized = self._pdf.optimize(PdfOptimizeRequest(pdf_handle=combined.pdf_handle), ro)
        return optimized.pdf_handle

    def ocr_pdf(
        self,
        file: str | PathLike[str] | BinaryIO,
        *,
        name: str | None = None,
        size: int | None = None,
        options: OcrPdfOptions | None = None,
        on_progress: Callable[[float], None] | None = None,
    ) -> PdfHandle:
        opt = options or OcrPdfOptions()
        uploaded = self._data.upload(file, name=name, size=size, on_progress=on_progress)
        valid = self._pdf.validate(
            PdfValidateRequest(
                unvalidated_file_handle=uploaded.unvalidated_file_handle,
                password=opt.password,
            ),
            _request_options(opt.timeout_ms),
        )
        return self.ocr_pdf_handle(ok_pdf(valid), opt)

    def ocr_pdf_handle(
        self, pdf_handle: PdfHandle, options: OcrPdfOptions | None = None
    ) -> PdfHandle:
        opt = options or OcrPdfOptions()
        ro = _request_options(opt.timeout_ms)
        oriented = self._pdf.orientation(PdfOrientationRequest(pdf_handle=pdf_handle), ro)
        pdf_handle = oriented.rotated_pdf_handle
        ocr = self._pdf.ocr_to_pdf(PdfOcrToPdfRequest(pdf_handle=pdf_handle), ro)
        optimized = self._pdf.optimize(PdfOptimizeRequest(pdf_handle=ocr.pdf_handle), ro)
        return optimized.pdf_handle


class AsyncFlow:
    def __init__(self, data: AsyncDataEp, img: AsyncImgEp, pdf: AsyncPdfEp) -> None:
        self._data = data
        self._img = img
        self._pdf = pdf

    async def ocr_img(
        self,
        file: str | PathLike[str] | BinaryIO,
        *,
        name: str | None = None,
        size: int | None = None,
        options: OcrImgOptions | None = None,
        on_progress: Callable[[float], None] | None = None,
    ) -> PdfHandle:
        opt = options or OcrImgOptions()
        uploaded = await self._data.upload(file, name=name, size=size, on_progress=on_progress)
        valid = await self._img.validate(
            ImgValidateRequest(unvalidated_file_handle=uploaded.unvalidated_file_handle),
            _request_options(opt.timeout_ms),
        )
        return await self.ocr_img_handle(ok_img(valid), opt)

    async def ocr_img_handle(
        self, img_handle: ImgHandle, options: OcrImgOptions | None = None
    ) -> PdfHandle:
        opt = options or OcrImgOptions()
        ro = _request_options(opt.timeout_ms)
        img_handles: list[ImgHandle] = []
        if _extract_documents(opt):
            docs = await self._img.find_documents(
                ImgFindDocumentsRequest(img_handle=img_handle), ro
            )
            for doc in docs.documents:
                ex = await self._img.extract_quadrilateral(
                    ImgExtractQuadrilateralRequest(
                        img_handle=img_handle, quadrilateral=doc.quadrilateral
                    ),
                    ro,
                )
                img_handles.append(ex.img_handle)
        if not img_handles:
            if _orient(opt):
                oriented = await self._img.orientation(
                    ImgOrientationRequest(img_handle=img_handle), ro
                )
                if oriented.orientation != 0:
                    img_handle = oriented.rotated_img_handle
            img_handles = [img_handle]
        else:
            for i, handle in enumerate(img_handles):
                if _orient(opt):
                    oriented = await self._img.orientation(
                        ImgOrientationRequest(img_handle=handle, doc_type="document"), ro
                    )
                    img_handles[i] = oriented.rotated_img_handle
                enhanced = await self._img.improve_contrast(
                    ImgImproveContrastRequest(img_handle=img_handles[i]), ro
                )
                img_handles[i] = enhanced.img_handle
        pdf_handles: list[PdfHandle] = []
        for handle in img_handles:
            ocrp = await self._img.ocr_to_pdf(
                ImgOcrToPdfRequest(img_handle=handle, options=opt.pdf_options), ro
            )
            pdf_handles.append(ocrp.pdf_handle)
        combined = await self._pdf.compose(
            PdfComposeRequest(pdfs=[PdfComposePdf(pdf_handle=ph) for ph in pdf_handles]), ro
        )
        # Each image is already a searchable PDF; a second OCR would duplicate the text layer.
        optimized = await self._pdf.optimize(
            PdfOptimizeRequest(pdf_handle=combined.pdf_handle), ro
        )
        return optimized.pdf_handle

    async def ocr_pdf(
        self,
        file: str | PathLike[str] | BinaryIO,
        *,
        name: str | None = None,
        size: int | None = None,
        options: OcrPdfOptions | None = None,
        on_progress: Callable[[float], None] | None = None,
    ) -> PdfHandle:
        opt = options or OcrPdfOptions()
        uploaded = await self._data.upload(file, name=name, size=size, on_progress=on_progress)
        valid = await self._pdf.validate(
            PdfValidateRequest(
                unvalidated_file_handle=uploaded.unvalidated_file_handle,
                password=opt.password,
            ),
            _request_options(opt.timeout_ms),
        )
        return await self.ocr_pdf_handle(ok_pdf(valid), opt)

    async def ocr_pdf_handle(
        self, pdf_handle: PdfHandle, options: OcrPdfOptions | None = None
    ) -> PdfHandle:
        opt = options or OcrPdfOptions()
        ro = _request_options(opt.timeout_ms)
        oriented = await self._pdf.orientation(PdfOrientationRequest(pdf_handle=pdf_handle), ro)
        pdf_handle = oriented.rotated_pdf_handle
        ocr = await self._pdf.ocr_to_pdf(PdfOcrToPdfRequest(pdf_handle=pdf_handle), ro)
        optimized = await self._pdf.optimize(
            PdfOptimizeRequest(pdf_handle=ocr.pdf_handle), ro
        )
        return optimized.pdf_handle
