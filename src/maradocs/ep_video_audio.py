from __future__ import annotations

from maradocs._util import job_poll_path
from maradocs.models.audio import AudioValidateRequest, AudioValidateResponse
from maradocs.models.misc import TaskCreatedResponse
from maradocs.models.video import VideoValidateRequest, VideoValidateResponse
from maradocs.request_options import RequestOptions
from maradocs.transport import AsyncTransport, SyncTransport


class VideoEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def validate(
        self, req: VideoValidateRequest, request_options: RequestOptions | None = None
    ) -> VideoValidateResponse:
        task = self._t.post_json("/video/validate", req, TaskCreatedResponse, request_options)
        return self._t.poll_result(
            job_poll_path("/video/validate/%s", task.job_id),
            VideoValidateResponse,
            request_options,
        )


class AsyncVideoEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def validate(
        self, req: VideoValidateRequest, request_options: RequestOptions | None = None
    ) -> VideoValidateResponse:
        task = await self._t.post_json(
            "/video/validate", req, TaskCreatedResponse, request_options
        )
        return await self._t.poll_result(
            job_poll_path("/video/validate/%s", task.job_id),
            VideoValidateResponse,
            request_options,
        )


class AudioEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def validate(
        self, req: AudioValidateRequest, request_options: RequestOptions | None = None
    ) -> AudioValidateResponse:
        task = self._t.post_json("/audio/validate", req, TaskCreatedResponse, request_options)
        return self._t.poll_result(
            job_poll_path("/audio/validate/%s", task.job_id),
            AudioValidateResponse,
            request_options,
        )


class AsyncAudioEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def validate(
        self, req: AudioValidateRequest, request_options: RequestOptions | None = None
    ) -> AudioValidateResponse:
        task = await self._t.post_json(
            "/audio/validate", req, TaskCreatedResponse, request_options
        )
        return await self._t.poll_result(
            job_poll_path("/audio/validate/%s", task.job_id),
            AudioValidateResponse,
            request_options,
        )
