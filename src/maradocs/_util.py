from __future__ import annotations

import os
from os import PathLike
from pathlib import Path
from typing import BinaryIO
from urllib.parse import quote

from maradocs.request_options import RequestOptions

# The backend waits 10 seconds per GET request, so this is up to one hour.
MAX_POLL_RETRIES = 360


def effective_timeout_ms(
    request_options: RequestOptions | None,
    default_timeout_ms: int | None,
) -> int | None:
    if request_options is not None and request_options.timeout_ms is not None:
        return request_options.timeout_ms
    return default_timeout_ms


def job_poll_path(poll_fmt: str, job_id: str) -> str:
    return poll_fmt % quote(job_id, safe="")


def truncate(data: bytes | str, n: int = 256) -> str:
    s = data.decode("utf-8", errors="replace") if isinstance(data, bytes) else data
    return s if len(s) <= n else s[:n] + "..."


def infer_stream_size(file: BinaryIO) -> int:
    if not file.seekable():
        raise TypeError("size is required unless the stream is seekable")
    pos = file.tell()
    file.seek(0, os.SEEK_END)
    size = file.tell() - pos
    file.seek(pos)
    return size


def resolve_upload_source(
    file: str | PathLike[str] | BinaryIO,
    name: str | None,
    size: int | None,
) -> tuple[str, int, BinaryIO, bool]:
    """Return (name, size, stream, owns_stream) for Path-or-stream upload."""
    if isinstance(file, (str, PathLike)):
        path = Path(file)
        resolved_name = name if name is not None else path.name
        resolved_size = size if size is not None else path.stat().st_size
        return resolved_name, resolved_size, path.open("rb"), True
    if name is None:
        raise TypeError("name is required when uploading a stream")
    resolved_size = size if size is not None else infer_stream_size(file)
    return name, resolved_size, file, False
