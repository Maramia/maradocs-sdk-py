# Changelog

## 0.3.0

- Structured documents (experimental, may change in any release): `pdf.to_document`, `img.to_document` and `email.to_document` return a `DocumentHandle` plus `warnings`. `client.document` exports it with `to_docling`, `to_markdown` and `to_text`; `data.download_docling` / `download_markdown` / `download_text` (and `create_download_*`) download the result. Sync and async. For emails, every PDF, image and attached email becomes its own document (up to depth 3), and attachments that could not be read are counted in `not_converted` and refunded.
- `PdfOptimizeRequest.page_size` (`none` or `a4`). With `a4`, pages are fitted onto DIN A4: larger pages are scaled down, smaller pages are centered on a white A4 page. Default is `none`.
- `ImgOrientationRequest.doc_type` (`auto`, `document` or `non_document`). Photos that are not documents are uprighted from scene content, in 90° steps. `auto` (the default) detects which path to use.
- `PdfOrientationRequest.rotate_non_document_pages`: also upright pages that are not documents. Default is off.
- `OcrImgOptions.orient` (default true). Set it to false to skip image orientation in the image OCR flow.
- Optional `file_ttl` on `WorkspaceCreateRequest` (seconds, 1 hour to 28 days).
- `collect_pdf_handles`, `collect_img_handles`, `collect_email_handles` and `collect_unvalidated_file_handles` walk an email and its attached emails.
- API errors with code 1 (`TASK_FAILED`, HTTP 503): a task failed for a reason that is not the client's fault (a service was unavailable, a timeout). The credits are refunded, and a retry may succeed.
- Fixed: methods that take an `EmailHandle` failed with 422 for emails without a `Date` header.
- Task-based methods wait up to one hour for a result. They gave up after 20 minutes.
- `flow.ocr_img` / `flow.ocr_img_handle` no longer runs a second OCR on the composed PDF. Each image is already a searchable PDF; the second pass added a duplicate invisible text layer and a second OCR charge.
- `flow.ocr_img` / `flow.ocr_img_handle` uprights images without a document crop before converting them to PDF. Each such image costs one extra orientation call. Turn off `orient` to skip it.
- **API behavior change**: email validation returns an attached email (.eml or .msg) as one attachment with its own email handle and attachments, up to depth 3. Before, the files of an attached .eml appeared in the outer attachments. Code that reads only the outer attachments has to walk the tree (see `collect_pdf_handles` / `collect_img_handles`).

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
