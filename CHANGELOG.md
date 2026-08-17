# Changelog

## 0.2.0

- Published on PyPI as `maradocs-sdk-py` (`import maradocs`).
- Shared `MaraDocsError` base; `ValidationError` / `ValidationVirus` renamed to `ValidationErrorException` / `ValidationVirusException`.
- Poll and S3 failures raise `PollTimeoutError` / `TransferError` instead of `RuntimeError`.
- `upload` / `flow.ocr_img` / `flow.ocr_pdf` take `Path | BinaryIO` (`name=` / `size=` keyword-only).
- Package is PEP 561 typed (`py.typed`); Pydantic/httpx pins relaxed to compatible ranges.
- Optional `use_proxy` / `proxy_url` on data upload and download models for the SSE-C encrypting/decrypting proxy.
- `DataEp.create_upload` and `create_download_pdf` / `jpeg` / `png` / `odt` / `unvalidated` (sync and async) mint **proxy-only** capability URLs (`CreateUploadResult` / `CreateDownloadProxyResult`). They never return SSE-C `post_url`/`post_header` or `url`/`headers`. Share only `proxy_url` with unauthenticated third parties.
- First-party `upload` / `download_*` strip `use_proxy` if present.

## 0.1.0

- Initial release: sync and async `MaraDocsClient` / `MaraDocsServer`.
- Pydantic models mirroring the public TypeScript SDK surface.
- httpx transport with async task polling, presigned upload/download, and `Flow` OCR helpers.
