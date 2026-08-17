from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class WorkspaceCreateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    subaccount: str | None = None


class WorkspaceCreateResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    subaccount: str | None
    workspace_id: str
    workspace_secret: str


class WorkspaceDeleteRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    workspace_id: str
    subaccount: str | None = None


class WorkspaceDeleteResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
