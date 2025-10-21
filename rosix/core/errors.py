"""
ROSIX Error Handling

This module provides error handling utilities for ROSIX operations.
"""

from .constants import ERROR_MESSAGES
from .types import ROSIX_Result


class ROSIXError(Exception):
    """Base exception for ROSIX errors."""

    def __init__(self, code: ROSIX_Result, message: str = None):
        self.code = code
        self.message = message or ERROR_MESSAGES.get(code, "Unknown error")
        super().__init__(self.message)


class InvalidHandleError(ROSIXError):
    """Raised when an invalid resource handle is used."""

    def __init__(self, handle: int):
        super().__init__(
            ROSIX_Result.INVALID_HANDLE, f"Invalid resource handle: {handle}"
        )


class PermissionDeniedError(ROSIXError):
    """Raised when permission is denied for an operation."""

    def __init__(self, operation: str):
        super().__init__(
            ROSIX_Result.PERMISSION_DENIED,
            f"Permission denied for operation: {operation}",
        )


class ResourceNotFoundError(ROSIXError):
    """Raised when a resource is not found."""

    def __init__(self, uri: str):
        super().__init__(ROSIX_Result.NOT_FOUND, f"Resource not found: {uri}")


class ResourceExistsError(ROSIXError):
    """Raised when a resource already exists."""

    def __init__(self, uri: str):
        super().__init__(ROSIX_Result.ALREADY_EXISTS, f"Resource already exists: {uri}")


class TimeoutError(ROSIXError):
    """Raised when an operation times out."""

    def __init__(self, operation: str):
        super().__init__(ROSIX_Result.TIMEOUT, f"Operation timeout: {operation}")


class InvalidParameterError(ROSIXError):
    """Raised when an invalid parameter is provided."""

    def __init__(self, parameter: str):
        super().__init__(ROSIX_Result.INVALID_PARAM, f"Invalid parameter: {parameter}")


class OutOfMemoryError(ROSIXError):
    """Raised when out of memory."""

    def __init__(self):
        super().__init__(ROSIX_Result.OUT_OF_MEMORY, "Out of memory")


class NotSupportedError(ROSIXError):
    """Raised when an operation is not supported."""

    def __init__(self, operation: str):
        super().__init__(
            ROSIX_Result.NOT_SUPPORTED, f"Operation not supported: {operation}"
        )


def strerror(error_code: ROSIX_Result) -> str:
    """Get error message for error code."""
    return ERROR_MESSAGES.get(error_code, "Unknown error")
