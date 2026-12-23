# MaraDocs Python SDK

[![PyPI](https://img.shields.io/pypi/v/maradocs-sdk-py.svg)](https://pypi.org/project/maradocs-sdk-py/)

[MaraDocs](https://maradocs.io) turns photos and scans into clean, usable documents. This is the official Python client for the [MaraDocs API](https://api.maradocs.io), mirroring the public TypeScript and Go SDKs.

## Installation

```bash
pip install maradocs-sdk-py
```

Requires Python 3.10+.

Dependencies: [Pydantic](https://docs.pydantic.dev/) 2.x, [httpx](https://www.python-httpx.org/) 0.27+.

## Quick start (sync)

```python
import os
from pathlib import Path

from maradocs import MaraDocsClient, MaraDocsServer
from maradocs.models.workspace import WorkspaceDeleteRequest

secret_key = os.environ["MARADOCS_SECRET_KEY"]

with MaraDocsServer(secret_key=secret_key) as server:
    ws = server.workspace.create()
    try:
        with MaraDocsClient(workspace_secret=ws.workspace_secret) as client:
            pdf = client.flow.ocr_img(Path("scan.jpg"))
            print(f"OCR PDF pages: {pdf.pages}")
    finally:
        server.workspace.delete(
            WorkspaceDeleteRequest(
                workspace_id=ws.workspace_id,
                subaccount=ws.subaccount,
            )
        )
```

## Quick start (async)

```python
import asyncio
import os
from maradocs import AsyncMaraDocsClient, AsyncMaraDocsServer
from maradocs.models.workspace import WorkspaceDeleteRequest

async def main() -> None:
    async with AsyncMaraDocsServer(secret_key=os.environ["MARADOCS_SECRET_KEY"]) as server:
        ws = await server.workspace.create()
        try:
            async with AsyncMaraDocsClient(workspace_secret=ws.workspace_secret) as client:
                ok = await client.healthcheck.ping()
                print("API reachable:", ok)
        finally:
            await server.workspace.delete(
                WorkspaceDeleteRequest(
                    workspace_id=ws.workspace_id,
                    subaccount=ws.subaccount,
                )
            )

asyncio.run(main())
```

## API surface

- **`MaraDocsClient` / `AsyncMaraDocsClient`** — workspace operations: `data`, `img`, `pdf`, `html`, `email`, `document` (experimental), `audio`, `video`, `flow`, `healthcheck`, and `info` (`WorkspaceInfo`).
- **`MaraDocsServer` / `AsyncMaraDocsServer`** — account operations: `account`, `workspace`, `webview`, `healthcheck`.

Pydantic models live under `maradocs.models` (e.g. `from maradocs.models.pdf import ok_pdf`).

Upload and flow helpers accept a `pathlib.Path` (name and size inferred) or a binary stream (`name=` required; `size=` inferred when the stream is seekable):

```python
from pathlib import Path

client.data.upload(Path("scan.jpg"))
client.flow.ocr_img(Path("scan.jpg"))

with open("scan.jpg", "rb") as f:
    client.data.upload(f, name="scan.jpg")
```

Per-request timeout override:

```python
from maradocs import RequestOptions

client.pdf.validate(req, request_options=RequestOptions(timeout_ms=120_000))
```

SDK errors subclass `MaraDocsError` (`ApiErrorException`, `ValidationErrorException`, `ValidationVirusException`, `PollTimeoutError`, `TransferError`).

HTTP status 503 (`TASK_FAILED`, code 1) means a task failed for a reason that is not yours: its credits are refunded and a retry may succeed.

## Structured documents (experimental)

May change in any release. Converts a source to a structured document (layout, reading order, tables; OCR for images and scans) and exports it.

| Method | Description |
|--------|-------------|
| `pdf.to_document` | Convert a PDF (up to 600 pages) |
| `img.to_document` | Convert an image |
| `email.to_document` | Convert an email; each PDF, image and attached email becomes its own document |
| `document.to_markdown` | Export as Markdown |
| `document.to_text` | Export as plain text |
| `document.to_docling` | Export as Docling JSON (`DoclingDocument`) |

```python
from maradocs.models.data import DataDownloadMarkdownRequest
from maradocs.models.document import DocumentToMarkdownRequest
from maradocs.models.pdf import PdfToDocumentRequest

doc = client.pdf.to_document(PdfToDocumentRequest(pdf_handle=pdf_handle))
md = client.document.to_markdown(
    DocumentToMarkdownRequest(document_handle=doc.document_handle)
)
markdown = client.data.download_markdown(
    DataDownloadMarkdownRequest(markdown_handle=md.markdown_handle)
).decode()
```

- `options=DocumentConversionOptions(ocr="auto" | "force" | "off")` controls OCR. `auto` (default) uses the text layer and OCRs images and scanned pages.
- Conversions of more than 20 pages run one at a time and can wait for others to finish: allow for well over 15 minutes.
- **Orientation:** pages must be upright. Text on sideways or upside-down pages is recognized, but its reading order can be wrong, without a warning. If the orientation is unknown, call `pdf.orientation` or `img.orientation` first and convert the `rotated_pdf_handle` or `rotated_img_handle` it returns. For emails, set `attachments=False` and convert the attachments separately.
- **Hidden text:** a document can contain text that is not visible in the source (white, tiny or clipped text in a PDF). Treat it as untrusted input, especially when you pass it to an LLM: hidden text can carry prompt injections.

## Attached emails

An attached email (`.eml` or `.msg`) is one attachment with its own email handle and attachments, up to depth 3. Use `collect_pdf_handles`, `collect_img_handles`, `collect_email_handles` and `collect_unvalidated_file_handles` (`maradocs.models.email`) to collect the files of the whole tree.

## Development

```bash
pip install -e ".[dev]"
ruff check .
ruff format .
```

## License

MIT — see [LICENSE.md](LICENSE.md).
