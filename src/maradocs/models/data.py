from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from maradocs.models.misc import (
    AudioHandle,
    DoclingHandle,
    ImgHandle,
    JpegHandle,
    MarkdownHandle,
    OdtHandle,
    PdfHandle,
    PngHandle,
    TextHandle,
    UnvalidatedFileHandle,
    VideoHandle,
)


class DataUploadRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    size: int
    name: str | None = None
    use_proxy: bool | None = None


class DataUploadResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    post_url: str
    post_header: dict[str, str]
    unvalidated_file_handle: UnvalidatedFileHandle
    proxy_url: str | None = None


class CreateUploadResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    proxy_url: str
    unvalidated_file_handle: UnvalidatedFileHandle


class CreateDownloadProxyResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    proxy_url: str


class DataDownloadPdfRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pdf_handle: PdfHandle
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadPdfResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadJpegRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    jpeg_handle: JpegHandle
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadJpegResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadPngRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    png_handle: PngHandle
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadPngResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadOdtRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    odt_handle: OdtHandle
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadOdtResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadUnvalidatedRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadUnvalidatedResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataMediaTypeRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle


class DataMediaTypeResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    media_type: str
    confidence: float


class VirusScanRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle


class VirusScanResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    virus_found: bool
    virus_info: str | None = None


class DataDownloadMp4Request(BaseModel):
    model_config = ConfigDict(extra="ignore")

    video_handle: VideoHandle
    constant_frame_rate: str | None = None
    audio_codec: str | None = None
    audio_bitrate: str | None = None
    format: str | None = None
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadMp4Response(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadMp3Request(BaseModel):
    model_config = ConfigDict(extra="ignore")

    audio_handle: AudioHandle
    bitrate: str | None = None
    format: str | None = None
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadMp3Response(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadWavRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    audio_handle: AudioHandle
    bit_depth: str | None = None
    format: str | None = None
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadWavResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadFlacRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    audio_handle: AudioHandle
    compression_level: int | None = None
    format: str | None = None
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadFlacResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadDoclingRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    docling_handle: DoclingHandle
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadDoclingResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadMarkdownRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    markdown_handle: MarkdownHandle
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadMarkdownResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None


class DataDownloadTextRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    text_handle: TextHandle
    expires_in: int | None = None
    use_proxy: bool | None = None


class DataDownloadTextResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    headers: dict[str, str]
    proxy_url: str | None = None
