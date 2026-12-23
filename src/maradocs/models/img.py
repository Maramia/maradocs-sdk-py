from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict

from maradocs.errors import ValidationErrorException, ValidationVirusException
from maradocs.models.document import DocumentConversionOptions, DocumentConversionResponse
from maradocs.models.misc import (
    ImgHandle,
    ImgToPdfOptions,
    JpegHandle,
    PdfHandle,
    PngHandle,
    Quadrilateral,
    UnvalidatedFileHandle,
)


class ImgValidateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle


class _ImgValidateInner(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    img_handle: ImgHandle | None = None
    error: str = ""
    virus: str = ""


class ImgValidateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    response: _ImgValidateInner


def ok_img(v: ImgValidateResponse) -> ImgHandle:
    inner = v.response
    match inner.class_name:
        case "ImgValidateResponseOk":
            if inner.img_handle is None:
                raise ValidationErrorException("missing img_handle")
            return inner.img_handle
        case "ImgValidateResponseError":
            raise ValidationErrorException(inner.error)
        case "ImgValidateResponseVirus":
            raise ValidationVirusException(inner.virus)
        case _:
            raise ValidationErrorException("unknown validation response type")


ImgDocType = Literal["auto", "document", "non_document"]
"""`auto` detects whether the image is a document, `document` uses text-based orientation only,
`non_document` uses scene orientation only."""


class ImgOrientationRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle
    doc_type: ImgDocType | None = None


class ImgOrientationResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    rotated_img_handle: ImgHandle
    orientation: int
    """Applied correction: 90 means the image was rotated 270° counter-clockwise, 0 is unchanged."""


class ImgRotateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle
    rotate: int


class ImgRotateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle


class ImgImproveContrastRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle


class ImgImproveContrastResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle


class ImgThumbnailRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle
    max_width: int
    max_height: int


class ImgThumbnailResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle


class ImgToPngRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle


class ImgToPngResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    png_handle: PngHandle


class ImgToJpegRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle
    quality: int | None = None
    progressive: bool | None = None


class ImgToJpegResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    jpeg_handle: JpegHandle


class ImgToPdfRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle
    options: ImgToPdfOptions | None = None


class ImgToPdfResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle


class ImgFindDocumentsRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle


class ImgFindDocumentsQuadrilateral(BaseModel):
    model_config = ConfigDict(extra="ignore")

    quadrilateral: Quadrilateral
    confidence: float


class ImgFindDocumentsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    documents: list[ImgFindDocumentsQuadrilateral]


class ImgExtractQuadrilateralRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle
    quadrilateral: Quadrilateral


class ImgExtractQuadrilateralResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle


class ImgOcrToPdfRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle
    options: ImgToPdfOptions | None = None


class ImgOcrToPdfResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle


class ImgToDocumentRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_handle: ImgHandle
    options: DocumentConversionOptions | None = None


class ImgToDocumentResponse(DocumentConversionResponse):
    pass
