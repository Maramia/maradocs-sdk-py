from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class RequestOptions(BaseModel):
    """Per-request overrides (mirrors TS/Go RequestOptions)."""

    model_config = ConfigDict(extra="forbid")

    timeout_ms: int | None = None
