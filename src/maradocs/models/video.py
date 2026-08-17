from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from maradocs.errors import ValidationErrorException, ValidationVirusException
from maradocs.models.misc import AudioMetadata, UnvalidatedFileHandle, VideoHandle, VideoMetadata


class VideoValidateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle


class _VideoValidateInner(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    video_handle: VideoHandle | None = None
    error: str = ""
    virus: str = ""


class VideoValidateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    source_video_metadata: VideoMetadata | None = None
    source_audio_metadata: AudioMetadata | None = None
    response: _VideoValidateInner


def ok_video(v: VideoValidateResponse) -> VideoHandle:
    inner = v.response
    match inner.class_name:
        case "VideoValidateResponseOk":
            if inner.video_handle is None:
                raise ValidationErrorException("missing video_handle")
            return inner.video_handle
        case "VideoValidateResponseError":
            raise ValidationErrorException(inner.error)
        case "VideoValidateResponseVirus":
            raise ValidationVirusException(inner.virus)
        case _:
            raise ValidationErrorException("unknown validation response type")
