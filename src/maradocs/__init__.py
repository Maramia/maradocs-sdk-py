"""MaraDocs Python SDK — sync and async clients for the MaraDocs API."""

from importlib.metadata import version

from maradocs.client import AsyncMaraDocsClient, MaraDocsClient, WorkspaceInfo
from maradocs.decode import decode_workspace_info
from maradocs.errors import (
    ApiErrorException,
    MaraDocsError,
    PollTimeoutError,
    TransferError,
    ValidationErrorException,
    ValidationVirusException,
)
from maradocs.request_options import RequestOptions
from maradocs.server import AsyncMaraDocsServer, MaraDocsServer

__version__ = version("maradocs-sdk-py")

__all__ = [
    "__version__",
    "ApiErrorException",
    "AsyncMaraDocsClient",
    "AsyncMaraDocsServer",
    "MaraDocsClient",
    "MaraDocsError",
    "MaraDocsServer",
    "PollTimeoutError",
    "RequestOptions",
    "TransferError",
    "ValidationErrorException",
    "ValidationVirusException",
    "WorkspaceInfo",
    "decode_workspace_info",
]
