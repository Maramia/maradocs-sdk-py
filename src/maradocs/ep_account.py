from __future__ import annotations

from urllib.parse import quote, urlencode

from maradocs.models.account import (
    AccountCreditsGetResponse,
    Subaccount,
    SubaccountCreateRequest,
    SubaccountOverview,
    SubaccountTransferHistory,
    SubaccountTransferType,
)
from maradocs.models.workspace import WorkspaceDeleteResponse
from maradocs.request_options import RequestOptions
from maradocs.transport import AsyncTransport, SyncTransport


class AccountEp:
    def __init__(self, transport: SyncTransport) -> None:
        self._t = transport

    def get_credits(self) -> AccountCreditsGetResponse:
        return self._t.get_json("/account/credits", AccountCreditsGetResponse)

    def create_subaccount(
        self, req: SubaccountCreateRequest | None = None
    ) -> Subaccount:
        body = req or SubaccountCreateRequest()
        return self._t.post_json("/account/subaccount", body, Subaccount)

    def delete_subaccount(self, subaccount_id: str) -> None:
        path = f"/account/subaccount/{quote(subaccount_id, safe='')}"
        self._t.delete_json(path, None, WorkspaceDeleteResponse)

    def get_subaccount_credits(self, subaccount_id: str) -> Subaccount:
        path = f"/account/subaccount/{quote(subaccount_id, safe='')}/credits"
        return self._t.get_json(path, Subaccount)

    def get_subaccount_transfers(
        self,
        subaccount_id: str,
        transfer_type: SubaccountTransferType,
        *,
        created_before: str | None = None,
        limit: int | None = None,
    ) -> SubaccountTransferHistory:
        base = f"/account/subaccount/{quote(subaccount_id, safe='')}/{transfer_type}"
        params: dict[str, str] = {}
        if created_before is not None:
            params["created_before"] = created_before
        if limit is not None:
            params["limit"] = str(limit)
        path = base + ("?" + urlencode(params) if params else "")
        return self._t.get_json(path, SubaccountTransferHistory)

    def reserve_credits(self, subaccount_id: str, amount: int) -> None:
        path = f"/account/subaccount/{quote(subaccount_id, safe='')}/reservation/{amount}"
        self._t.patch_json(path, None, None)

    def release_credits(self, subaccount_id: str, amount: int) -> None:
        path = f"/account/subaccount/{quote(subaccount_id, safe='')}/release/{amount}"
        self._t.patch_json(path, None, None)

    def get_subaccounts(self, start_at: str | None = None) -> SubaccountOverview:
        path = "/account/subaccounts/credits"
        if start_at:
            path += "?start_at=" + quote(start_at, safe="")
        return self._t.get_json(path, SubaccountOverview)


class AsyncAccountEp:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def get_credits(self) -> AccountCreditsGetResponse:
        return await self._t.get_json("/account/credits", AccountCreditsGetResponse)

    async def create_subaccount(
        self, req: SubaccountCreateRequest | None = None
    ) -> Subaccount:
        body = req or SubaccountCreateRequest()
        return await self._t.post_json("/account/subaccount", body, Subaccount)

    async def delete_subaccount(self, subaccount_id: str) -> None:
        path = f"/account/subaccount/{quote(subaccount_id, safe='')}"
        await self._t.delete_json(path, None, WorkspaceDeleteResponse)

    async def get_subaccount_credits(self, subaccount_id: str) -> Subaccount:
        path = f"/account/subaccount/{quote(subaccount_id, safe='')}/credits"
        return await self._t.get_json(path, Subaccount)

    async def get_subaccount_transfers(
        self,
        subaccount_id: str,
        transfer_type: SubaccountTransferType,
        *,
        created_before: str | None = None,
        limit: int | None = None,
    ) -> SubaccountTransferHistory:
        base = f"/account/subaccount/{quote(subaccount_id, safe='')}/{transfer_type}"
        params: dict[str, str] = {}
        if created_before is not None:
            params["created_before"] = created_before
        if limit is not None:
            params["limit"] = str(limit)
        path = base + ("?" + urlencode(params) if params else "")
        return await self._t.get_json(path, SubaccountTransferHistory)

    async def reserve_credits(self, subaccount_id: str, amount: int) -> None:
        path = f"/account/subaccount/{quote(subaccount_id, safe='')}/reservation/{amount}"
        await self._t.patch_json(path, None, None)

    async def release_credits(self, subaccount_id: str, amount: int) -> None:
        path = f"/account/subaccount/{quote(subaccount_id, safe='')}/release/{amount}"
        await self._t.patch_json(path, None, None)

    async def get_subaccounts(self, start_at: str | None = None) -> SubaccountOverview:
        path = "/account/subaccounts/credits"
        if start_at:
            path += "?start_at=" + quote(start_at, safe="")
        return await self._t.get_json(path, SubaccountOverview)
