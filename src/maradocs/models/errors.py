"""Re-export error types (TypeScript SDK: models/errors)."""

from maradocs.errors import (
    ApiError,
    ApiErrorException,
    HttpErrorResponse,
    MaraDocsError,
    PollTimeoutError,
    TransferError,
    ValidationErrorException,
    ValidationVirusException,
)

__all__ = [
    "ApiError",
    "ApiErrorException",
    "HttpErrorResponse",
    "MaraDocsError",
    "PollTimeoutError",
    "TransferError",
    "ValidationErrorException",
    "ValidationVirusException",
]
