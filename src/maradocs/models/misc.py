from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict


class FileHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    reference: str
    size: int
    expires_at: datetime


class UnvalidatedFileHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle


class ImgHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle
    width: int
    height: int


class PdfPageSize(BaseModel):
    model_config = ConfigDict(extra="ignore")

    width: int
    height: int


class PdfHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle
    pages: int


class PngHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle
    width: int
    height: int


class JpegHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle
    width: int
    height: int


class OdtHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle
    pages: int


class HtmlHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle


class DocumentHandle(BaseModel):
    """Structured document (experimental).

    The stored format is internal and may change: treat the handle as opaque and export it with
    `document.to_markdown()`, `to_text()` or `to_docling()`. `pages` is 0 for an email body.
    """

    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle
    pages: int


class DoclingHandle(BaseModel):
    """Docling JSON file (DoclingDocument, experimental)."""

    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle


class MarkdownHandle(BaseModel):
    """Markdown file (UTF-8, experimental)."""

    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle


class TextHandle(BaseModel):
    """Plain text file (UTF-8, experimental)."""

    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle


class AudioMetadata(BaseModel):
    model_config = ConfigDict(extra="ignore")

    sample_rate_hz: int
    channels: int
    bit_depth: int
    codec: str
    container_format: str
    bit_rate_kbps: int


class VideoMetadata(BaseModel):
    model_config = ConfigDict(extra="ignore")

    frame_rate: float
    codec: str
    container_format: str
    bit_rate_kbps: int | None = None
    pixel_format: str | None = None


class VideoHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle
    width: int
    height: int
    duration_ms: int


class AudioHandle(BaseModel):
    model_config = ConfigDict(extra="ignore")

    signed_hash: str
    file_handle: FileHandle
    duration_ms: int


class TaskCreatedResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    job_id: str
    tokens_spent: int


class RelativePosition(BaseModel):
    model_config = ConfigDict(extra="ignore")

    x: float
    y: float


class Quadrilateral(BaseModel):
    model_config = ConfigDict(extra="ignore")

    top_left: RelativePosition
    top_right: RelativePosition
    bottom_right: RelativePosition
    bottom_left: RelativePosition


PdfImgColor = Literal["original", "grayscale", "monochrome"]


class EmbedInBlankPage(BaseModel):
    model_config = ConfigDict(extra="ignore")

    size: PdfPageSize
    position: str


class ImgToPdfOptions(BaseModel):
    model_config = ConfigDict(extra="ignore")

    img_quality: int | None = None
    img_color: PdfImgColor | None = None
    max_size: PdfPageSize | None = None
    max_dpi: int | None = None
    min_dpi: int | None = None
    embed_in_blank_page: EmbedInBlankPage | None = None


class OcrImgOptions(BaseModel):
    """Client-only options for Flow.ocr_img (not part of API JSON)."""

    extract_document: bool | None = None
    orient: bool | None = None
    """Upright images before PDF conversion. Document crops are corrected from their text. Images
    without a crop are corrected from their text if they are documents, otherwise from scene
    content, in 90° steps. None means True."""
    pdf_options: ImgToPdfOptions | None = None
    timeout_ms: int | None = None


class OcrPdfOptions(BaseModel):
    """Client-only options for Flow.ocr_pdf."""

    password: str | None = None
    timeout_ms: int | None = None
