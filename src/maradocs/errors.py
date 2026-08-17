from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class MaraDocsError(Exception):
    """Base for all SDK errors — `except MaraDocsError` catches the family."""


class ApiError(BaseModel):
    model_config = ConfigDict(extra="ignore")

    code: int
    name: str
    message: str


class HttpErrorResponse(BaseModel):
    model_config = ConfigDict(extra="ignore", populate_by_name=True)

    status_code: int
    api_error: ApiError


class ApiErrorException(MaraDocsError):
    """Raised when the API returns a structured HTTP error body."""

    def __init__(self, status_code: int, details: ApiError) -> None:
        self.status_code = status_code
        self.details = details
        super().__init__(f"[{details.code}] {details.name}: {details.message}")

    @classmethod
    def from_http_response(cls, body: HttpErrorResponse) -> ApiErrorException:
        return cls(body.status_code, body.api_error)


class ValidationErrorException(MaraDocsError):
    """Logical validation failure from validate-style endpoints."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(f"validation failed: {message}")


class ValidationVirusException(MaraDocsError):
    """Virus detected during validation."""

    def __init__(self, virus: str) -> None:
        self.virus = virus
        super().__init__(f"virus detected: {virus}")


class PollTimeoutError(MaraDocsError):
    """Raised when a polled job does not finish within MAX_POLL_RETRIES."""


class TransferError(MaraDocsError):
    """Raised when a presigned S3 upload or download fails."""
