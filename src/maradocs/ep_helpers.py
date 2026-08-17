from __future__ import annotations

from typing import TypeVar

from pydantic import BaseModel

from maradocs._util import job_poll_path
from maradocs.models.misc import TaskCreatedResponse
from maradocs.request_options import RequestOptions
from maradocs.transport import AsyncTransport, SyncTransport

T = TypeVar("T", bound=BaseModel)


def post_poll_sync(
    t: SyncTransport,
    post_path: str,
    req: BaseModel | None,
    poll_fmt: str,
    out_model: type[T],
    request_options: RequestOptions | None = None,
) -> T:
    task = t.post_json(post_path, req, TaskCreatedResponse, request_options)
    return t.poll_result(job_poll_path(poll_fmt, task.job_id), out_model, request_options)


async def post_poll_async(
    t: AsyncTransport,
    post_path: str,
    req: BaseModel | None,
    poll_fmt: str,
    out_model: type[T],
    request_options: RequestOptions | None = None,
) -> T:
    task = await t.post_json(post_path, req, TaskCreatedResponse, request_options)
    return await t.poll_result(
        job_poll_path(poll_fmt, task.job_id), out_model, request_options
    )
