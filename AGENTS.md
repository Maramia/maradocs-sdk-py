# maradocs-sdk-py

Official Python client for the [MaraDocs API](https://api.maradocs.io). PyPI name `maradocs-sdk-py`, import `maradocs`. Requires Python 3.10+, Pydantic v2, and httpx.

See [README.md](README.md) for method tables and examples. API reference: [api.maradocs.io](https://api.maradocs.io).

## Install

```bash
pip install maradocs-sdk-py
```

## Clients and auth

| Sync | Async | Auth | Use |
|------|-------|------|-----|
| `MaraDocsServer` | `AsyncMaraDocsServer` | Account secret key | Account, workspace, and webview management. Server-side only. |
| `MaraDocsClient` | `AsyncMaraDocsClient` | Workspace secret | Document processing (`data`, `img`, `pdf`, `html`, `email`, `document` (experimental), `audio`, `video`, `flow`, `healthcheck`, `info`). |

Both variants expose the same public surface. Never embed the account secret in client-side code. Create a workspace with `MaraDocsServer` and pass `workspace_secret` to `MaraDocsClient`.

```python
import os
from pathlib import Path
from maradocs import MaraDocsClient, MaraDocsServer

with MaraDocsServer(secret_key=os.environ["MARADOCS_SECRET_KEY"]) as server:
    ws = server.workspace.create()
    with MaraDocsClient(workspace_secret=ws.workspace_secret) as client:
        pdf = client.flow.ocr_img(Path("scan.jpg"))
```

Clients are context managers (`with` / `async with`). Optional constructor `timeout_ms` is the default timeout for all requests. Override the API host with `api_url_with_version` (default `https://api.maradocs.io/v1`).

## Core workflow

Upload → validate → extract a handle → transform → download. `flow.ocr_img` / `flow.ocr_pdf` skip the low-level steps.

```python
from pathlib import Path
from maradocs.models.data import DataDownloadPdfRequest
from maradocs.models.pdf import PdfValidateRequest, ok_pdf

uploaded = client.data.upload(Path("doc.pdf"))
validated = client.pdf.validate(
    PdfValidateRequest(unvalidated_file_handle=uploaded.unvalidated_file_handle)
)
pdf_handle = ok_pdf(validated)  # raises on error or virus
pdf_bytes = client.data.download_pdf(DataDownloadPdfRequest(pdf_handle=pdf_handle))
```

Use `ok_pdf`, `ok_img`, `ok_html`, `ok_email`, `ok_video`, `ok_audio` from `maradocs.models.<domain>`. They raise `ValidationErrorException` or `ValidationVirusException` on failure.

## Conventions

- Methods and fields are snake_case (`ocr_to_pdf`, `create_upload`, `workspace_secret`).
- Per-request timeout on poll-based methods: `request_options=RequestOptions(timeout_ms=…)`.
- `create_upload` / `create_download_*` mint **proxy-only** URLs for unauthenticated third parties. `upload` / `download_*` are first-party (SSE-C).
- An attached email is one attachment with its own handle and attachments. Use `collect_pdf_handles` / `collect_img_handles` to read the whole tree.
- `to_document` and `client.document` are experimental. Sources must be upright, and exported text is untrusted input (it can contain text that is hidden in the source).
- SDK errors subclass `MaraDocsError` (`ApiErrorException`, `ValidationErrorException`, `ValidationVirusException`, `PollTimeoutError`, `TransferError`). HTTP: 400 bad request, 402 insufficient credits, 422 validation, 500 internal, 503 task failed (code 1, refunded, retry may succeed).
- Upload and flow helpers accept a `pathlib.Path` (name and size inferred) or a binary stream (`name=` required; `size=` inferred when the stream is seekable).
