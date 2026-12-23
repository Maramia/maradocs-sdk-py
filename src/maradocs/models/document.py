"""Structured documents: conversion options and exports of a DocumentHandle.

Experimental: may change in any release.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from maradocs.models.misc import DoclingHandle, DocumentHandle, MarkdownHandle, TextHandle

DOCUMENT_MAX_PAGES = 20
"""Conversions up to this many pages run on the normal queue."""

DOCUMENT_MAX_PAGES_HUGE = 600
"""Largest accepted conversion. Above DOCUMENT_MAX_PAGES, conversions run one at a time."""

DocumentOcrMode = Literal["auto", "force", "off"]
"""`auto` uses the text layer and OCRs images and scanned pages, `force` OCRs every page and
ignores the text layer, `off` reads the text layer only."""

DocumentWarningKind = Literal["ocr_rejected", "partial_conversion"] | str
"""The API may add kinds, so unknown values are accepted."""

SkippedReason = Literal["unsupported", "invalid", "max_depth"] | str
"""Why an email attachment was not converted. The API may add reasons, so unknown values are
accepted."""


class DocumentConversionOptions(BaseModel):
    model_config = ConfigDict(extra="ignore")

    ocr: DocumentOcrMode | None = None


class DocumentWarning(BaseModel):
    """A part of the source that could not be converted. The document is still returned."""

    model_config = ConfigDict(extra="ignore")

    page: int | None = None
    kind: DocumentWarningKind
    message: str


class DocumentConversionResponse(BaseModel):
    """Common fields of a conversion to a structured document."""

    model_config = ConfigDict(extra="ignore")

    document_handle: DocumentHandle
    warnings: list[DocumentWarning] = Field(default_factory=list)


class DocumentToDoclingRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    document_handle: DocumentHandle


class DocumentToDoclingResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    docling_handle: DoclingHandle


class DocumentToMarkdownRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    document_handle: DocumentHandle


class DocumentToMarkdownResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    markdown_handle: MarkdownHandle


class DocumentToTextRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    document_handle: DocumentHandle


class DocumentToTextResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    text_handle: TextHandle
