from __future__ import annotations

import base64
import binascii
import json

from pydantic import BaseModel, ConfigDict


class WorkspaceInfo(BaseModel):
    """Fields decoded from a workspace secret (publishable JWT payload)."""

    model_config = ConfigDict(extra="ignore")

    account_id: str
    subaccount: str | None = None
    workspace_id: str
    encryption_key: bytes


def decode_workspace_info(token: str) -> WorkspaceInfo:
    """Decode workspace secret the same way as the TypeScript/Go SDKs."""
    try:
        decoded = base64.b64decode(token)
    except binascii.Error as exc:
        raise ValueError("decode workspace secret") from exc
    if len(decoded) <= 64:
        raise ValueError("workspace secret too short")
    try:
        payload = json.loads(decoded[64:].decode("utf-8"))
        enc = base64.b64decode(payload["encryption_key"])
    except (json.JSONDecodeError, UnicodeDecodeError, binascii.Error, KeyError, TypeError) as exc:
        raise ValueError("decode workspace secret") from exc
    return WorkspaceInfo(
        account_id=payload["account_id"],
        subaccount=payload.get("subaccount"),
        workspace_id=payload["workspace_id"],
        encryption_key=enc,
    )
