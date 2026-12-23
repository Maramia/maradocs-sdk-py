from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_serializer

from maradocs.errors import ValidationErrorException, ValidationVirusException
from maradocs.models.data import DataMediaTypeResponse
from maradocs.models.document import (
    DocumentConversionOptions,
    DocumentConversionResponse,
    DocumentWarning,
    SkippedReason,
)
from maradocs.models.img import ImgValidateResponse
from maradocs.models.misc import (
    DocumentHandle,
    FileHandle,
    HtmlHandle,
    ImgHandle,
    PdfHandle,
    UnvalidatedFileHandle,
)
from maradocs.models.pdf import PdfValidateResponse

EMAIL_MAX_DEPTH = 3
"""Attached emails are validated and converted up to this depth (the email itself is depth 1)."""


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

    @model_serializer(mode="wrap")
    def _keep_date(self, serializer: Callable[[EmailHandle], dict[str, Any]]) -> dict[str, Any]:
        # The API requires `date`, null for an email without a Date header.
        data = serializer(self)
        data["date"] = self.date
        return data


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


class EmailToDocumentRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    email_handle: EmailHandle
    options: DocumentConversionOptions | None = None
    attachments: bool | None = None
    """Also convert the PDF, image and email attachments, each to its own document. None uses the
    API default (True)."""


class EmailToDocumentAttachment(BaseModel):
    model_config = ConfigDict(extra="ignore")

    name: str | None = None
    document_handle: DocumentHandle | None = None
    """None if the attachment was skipped."""
    skipped_reason: SkippedReason | None = None
    warnings: list[DocumentWarning] = Field(default_factory=list)
    attachments: list[EmailToDocumentAttachment] = Field(default_factory=list)
    """Attachments of an attached email."""


class EmailToDocumentCount(BaseModel):
    model_config = ConfigDict(extra="ignore")

    emails: int = 0
    pdfs: int = 0
    pdf_pages: int = 0
    imgs: int = 0


class EmailToDocumentResponse(DocumentConversionResponse):
    """`document_handle` holds the headers and the body."""

    attachments: list[EmailToDocumentAttachment] = Field(default_factory=list)
    not_converted: EmailToDocumentCount | None = None
    """Attachments that passed validation but could not be read, with everything attached to them.
    Their credits are refunded."""


def _class_name(attachment: EmailAttachment) -> str | None:
    validated = attachment.validated
    return validated.get("class_name") if isinstance(validated, dict) else None


def _walk_emails(email: EmailHandle) -> Iterator[EmailHandle]:
    yield email
    for attachment in email.attachments:
        if _class_name(attachment) == "EmailValidateResponse":
            nested = EmailValidateResponse.model_validate(attachment.validated).response
            if nested.class_name == "EmailValidateResponseOk" and nested.email_handle is not None:
                yield from _walk_emails(nested.email_handle)


def collect_email_handles(email: EmailHandle) -> list[EmailHandle]:
    """The email itself, followed by all successfully validated attached emails."""
    return list(_walk_emails(email))


def collect_unvalidated_file_handles(email: EmailHandle) -> list[UnvalidatedFileHandle]:
    """File handles of all attachments of an email and its attached emails."""
    return [a.unvalidated_file_handle for e in _walk_emails(email) for a in e.attachments]


def collect_pdf_handles(email: EmailHandle) -> list[PdfHandle]:
    """All successfully validated PDFs of an email and its attached emails."""
    handles: list[PdfHandle] = []
    for e in _walk_emails(email):
        for attachment in e.attachments:
            if _class_name(attachment) == "PdfValidateResponse":
                pdf = PdfValidateResponse.model_validate(attachment.validated).response
                if pdf.class_name == "PdfValidateResponseOk" and pdf.pdf_handle is not None:
                    handles.append(pdf.pdf_handle)
    return handles


def collect_img_handles(email: EmailHandle) -> list[ImgHandle]:
    """All successfully validated images of an email and its attached emails."""
    handles: list[ImgHandle] = []
    for e in _walk_emails(email):
        for attachment in e.attachments:
            if _class_name(attachment) == "ImgValidateResponse":
                img = ImgValidateResponse.model_validate(attachment.validated).response
                if img.class_name == "ImgValidateResponseOk" and img.img_handle is not None:
                    handles.append(img.img_handle)
    return handles
