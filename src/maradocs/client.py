from __future__ import annotations

from maradocs.api_url import DEFAULT_API_URL_V1
from maradocs.decode import WorkspaceInfo, decode_workspace_info
from maradocs.ep_data import AsyncDataEp, DataEp
from maradocs.ep_document import AsyncDocumentEp, DocumentEp
from maradocs.ep_healthcheck import AsyncHealthcheckEp, HealthcheckEp
from maradocs.ep_html_email import AsyncEmailEp, AsyncHtmlEp, EmailEp, HtmlEp
from maradocs.ep_img import AsyncImgEp, ImgEp
from maradocs.ep_pdf import AsyncPdfEp, PdfEp
from maradocs.ep_video_audio import AsyncAudioEp, AsyncVideoEp, AudioEp, VideoEp
from maradocs.flow import AsyncFlow, Flow
from maradocs.transport import AsyncTransport, SyncTransport


class MaraDocsClient:
    """Workspace-scoped MaraDocs client (sync)."""

    def __init__(
        self,
        workspace_secret: str,
        *,
        api_url_with_version: str | None = None,
        timeout_ms: int | None = None,
    ) -> None:
        self.info = decode_workspace_info(workspace_secret)
        api = (api_url_with_version or DEFAULT_API_URL_V1).strip()
        self._transport = SyncTransport(workspace_secret, api, timeout_ms)
        self.healthcheck = HealthcheckEp(api, timeout_ms)
        self.data = DataEp(self._transport)
        self.img = ImgEp(self._transport)
        self.pdf = PdfEp(self._transport)
        self.video = VideoEp(self._transport)
        self.audio = AudioEp(self._transport)
        self.html = HtmlEp(self._transport)
        self.email = EmailEp(self._transport)
        self.document = DocumentEp(self._transport)
        self.flow = Flow(self.data, self.img, self.pdf)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> MaraDocsClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncMaraDocsClient:
    """Workspace-scoped MaraDocs client (async)."""

    def __init__(
        self,
        workspace_secret: str,
        *,
        api_url_with_version: str | None = None,
        timeout_ms: int | None = None,
    ) -> None:
        self.info = decode_workspace_info(workspace_secret)
        api = (api_url_with_version or DEFAULT_API_URL_V1).strip()
        self._transport = AsyncTransport(workspace_secret, api, timeout_ms)
        self.healthcheck = AsyncHealthcheckEp(api, timeout_ms)
        self.data = AsyncDataEp(self._transport)
        self.img = AsyncImgEp(self._transport)
        self.pdf = AsyncPdfEp(self._transport)
        self.video = AsyncVideoEp(self._transport)
        self.audio = AsyncAudioEp(self._transport)
        self.html = AsyncHtmlEp(self._transport)
        self.email = AsyncEmailEp(self._transport)
        self.document = AsyncDocumentEp(self._transport)
        self.flow = AsyncFlow(self.data, self.img, self.pdf)

    async def aclose(self) -> None:
        await self._transport.aclose()

    async def __aenter__(self) -> AsyncMaraDocsClient:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()


__all__ = ["MaraDocsClient", "AsyncMaraDocsClient", "WorkspaceInfo"]
