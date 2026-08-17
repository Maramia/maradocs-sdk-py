from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict

SubaccountTransferType = Literal["reservation", "release"]


class Subaccount(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: str
    available_credits: int
    created_at: datetime


class SubaccountCreateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")


class CreateSubaccount(BaseModel):
    """Optional body when creating a subaccount with an initial reservation."""

    model_config = ConfigDict(extra="ignore")

    reservation: int


class AccountCreditsGetResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    credits: int


class SubaccountCreditsGetResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    available_credits: int


class SubaccountOverview(BaseModel):
    model_config = ConfigDict(extra="ignore")

    subaccounts: list[Subaccount]


class SubaccountTransfer(BaseModel):
    model_config = ConfigDict(extra="ignore")

    amount: int
    created_at: datetime
    transfer_type: SubaccountTransferType


class SubaccountTransferHistory(BaseModel):
    model_config = ConfigDict(extra="ignore")

    transfers: list[SubaccountTransfer]


class SpentCredit(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: str
    spent: int
    reimbursed: bool
    created_at: datetime


class SpentCredits(BaseModel):
    model_config = ConfigDict(extra="ignore")

    account_spending: list[SpentCredit]
    subaccount_spending: dict[str, list[SpentCredit]]


class AccountSecret(BaseModel):
    model_config = ConfigDict(extra="ignore")

    account_id: str
    seed: str
