from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict

from maradocs.errors import ValidationErrorException, ValidationVirusException
from maradocs.models.document import DocumentConversionOptions, DocumentConversionResponse
from maradocs.models.misc import ImgHandle, PdfHandle, PdfImgColor, UnvalidatedFileHandle


class PdfValidateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle
    password: str | None = None


class _PdfValidateInner(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    pdf_handle: PdfHandle | None = None
    error: str = ""
    virus: str = ""


class PdfValidateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    response: _PdfValidateInner


def ok_pdf(v: PdfValidateResponse) -> PdfHandle:
    inner = v.response
    match inner.class_name:
        case "PdfValidateResponseOk":
            if inner.pdf_handle is None:
                raise ValidationErrorException("missing pdf_handle")
            return inner.pdf_handle
        case "PdfValidateResponseError":
            raise ValidationErrorException(inner.error)
        case "PdfValidateResponseVirus":
            raise ValidationVirusException(inner.virus)
        case _:
            raise ValidationErrorException("unknown validation response type")


class PdfComposePdfPage(BaseModel):
    model_config = ConfigDict(extra="ignore")

    page_number: int
    rotation: int | None = None


class PdfComposePdf(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
    pages: list[PdfComposePdfPage] | None = None


class PdfComposeRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdfs: list[PdfComposePdf]


class PdfComposeResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle


class PdfRotateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
    rotate: list[list[int]]


class PdfRotateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle


PdfPageNormalization = Literal["none", "a4"]
"""`a4` fits every page onto DIN A4 (portrait or landscape by aspect ratio): larger pages are scaled
down, smaller pages are centered on a white A4 page."""


class PdfOptimizeRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
    image_dpi: int | None = None
    image_quality: int | None = None
    image_color: PdfImgColor | None = None
    page_size: PdfPageNormalization | None = None


class PdfOptimizeResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle


class PdfToImgRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
    pages: list[int] | None = None
    dpi: int | None = None


class PdfToImgResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handles: list[ImgHandle]


class PdfOrientationRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
    rotate_non_document_pages: bool | None = None
    """Also upright pages that are not documents (for example photos) from scene content."""


class PdfOrientationResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    orientations: list[int]
    rotated_pdf_handle: PdfHandle


class PdfOcrToPdfRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle


class PdfOcrToPdfResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle


class PdfToDocumentRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
    options: DocumentConversionOptions | None = None


class PdfToDocumentResponse(DocumentConversionResponse):
    pass
