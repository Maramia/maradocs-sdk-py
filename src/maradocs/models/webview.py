from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from maradocs.models.misc import FileHandle, ImgHandle, PdfHandle


class WebviewOpenRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    language: str | None = None
    allow_user_upload: bool | None = None
    allow_user_download: bool | None = None
    with_files: list[FileHandle] | None = None


class WebviewOpenResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str


class WebviewAddFileRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    file_handle: FileHandle


class WebviewAddFileResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")


class WebviewStatusResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    status: str


class WebviewResultsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    uploaded_pdfs: list[PdfHandle]
    uploaded_imgs: list[ImgHandle]
    processed_pdfs: list[PdfHandle]
