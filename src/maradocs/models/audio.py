from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from maradocs.errors import ValidationErrorException, ValidationVirusException
from maradocs.models.misc import AudioHandle, AudioMetadata, UnvalidatedFileHandle


class AudioValidateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    unvalidated_file_handle: UnvalidatedFileHandle


class _AudioValidateInner(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    audio_handle: AudioHandle | None = None
    error: str = ""
    virus: str = ""


class AudioValidateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    class_name: str
    source_audio_metadata: AudioMetadata | None = None
    response: _AudioValidateInner


def ok_audio(v: AudioValidateResponse) -> AudioHandle:
    inner = v.response
    match inner.class_name:
        case "AudioValidateResponseOk":
            if inner.audio_handle is None:
                raise ValidationErrorException("missing audio_handle")
            return inner.audio_handle
        case "AudioValidateResponseError":
            raise ValidationErrorException(inner.error)
        case "AudioValidateResponseVirus":
            raise ValidationVirusException(inner.virus)
        case _:
            raise ValidationErrorException("unknown validation response type")
