from __future__ import annotations

from collections.abc import Callable
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_serializer

from maradocs.errors import ValidationErrorException, ValidationVirusException
from maradocs.models.data import DataMediaTypeResponse
from maradocs.models.misc import FileHandle, HtmlHandle, PdfHandle, UnvalidatedFileHandle


class NamedAddress(BaseModel):
    model_config = ConfigDict(extra="ignore")

    name: str | None
    address: str

    @model_serializer(mode="wrap")
    def _keep_name(self, serializer: Callable[[NamedAddress], dict[str, Any]]) -> dict[str, Any]:
        data = serializer(self)
        data["name"] = self.name
        return data


class EmailAttachment(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    unvalidated_file_handle: UnvalidatedFileHandle
    media_type: DataMediaTypeResponse
    validated: Any = None
    name: str | None = None
    content_id: str | None = None
    content_disposition: str | None = None


class EmailHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str = "EmailHandle"
    file_handle: FileHandle
    signed_hash: str
    from_addr: list[NamedAddress]
    to_addr: list[NamedAddress]
    cc_addr: list[NamedAddress]
    bcc_addr: list[NamedAddress]
    date: str | None = None
    subject: str | None = None
    text_body: UnvalidatedFileHandle | None = None
    html_body: UnvalidatedFileHandle | None = None
    attachments: list[EmailAttachment] = Field(default_factory=list)


class EmailValidateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle


class _EmailValidateInner(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    email_handle: EmailHandle | None = None
    error: str = ""
    virus: str = ""


class EmailValidateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    response: _EmailValidateInner


def ok_email(v: EmailValidateResponse) -> EmailHandle:
    inner = v.response
    match inner.class_name:
        case "EmailValidateResponseOk":
            if inner.email_handle is None:
                raise ValidationErrorException("missing email_handle")
            return inner.email_handle
        case "EmailValidateResponseError":
            raise ValidationErrorException(inner.error)
        case "EmailValidateResponseVirus":
            raise ValidationVirusException(inner.virus)
        case _:
            raise ValidationErrorException("unknown validation response type")


class EmailTemplateLabels(BaseModel):
    model_config = ConfigDict(extra="ignore")

    from_label: str
    to_label: str
    cc_label: str
    date_label: str


class EmailToHtmlOptions(BaseModel):
    model_config = ConfigDict(extra="ignore")

    locale: str | None = None
    labels: EmailTemplateLabels | None = None


class EmailToHtmlRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    email_handle: EmailHandle
    options: EmailToHtmlOptions | None = None


class EmailToHtmlResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    html_handle: HtmlHandle


class EmailToPdfRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    email_handle: EmailHandle
    options_html: EmailToHtmlOptions | None = None


class EmailToPdfResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
