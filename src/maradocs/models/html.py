from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from maradocs.errors import ValidationErrorException, ValidationVirusException
from maradocs.models.misc import HtmlHandle, PdfHandle, UnvalidatedFileHandle


class HtmlValidateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle


class _HtmlValidateInner(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    html_handle: HtmlHandle | None = None
    error: str = ""
    virus: str = ""


class HtmlValidateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    response: _HtmlValidateInner


def ok_html(v: HtmlValidateResponse) -> HtmlHandle:
    inner = v.response
    match inner.class_name:
        case "HtmlValidateResponseOk":
            if inner.html_handle is None:
                raise ValidationErrorException("missing html_handle")
            return inner.html_handle
        case "HtmlValidateResponseError":
            raise ValidationErrorException(inner.error)
        case "HtmlValidateResponseVirus":
            raise ValidationVirusException(inner.virus)
        case _:
            raise ValidationErrorException("unknown validation response type")


class HtmlToPdfRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    html_handle: HtmlHandle


class HtmlToPdfResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
