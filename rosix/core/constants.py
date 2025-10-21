"""
ROSIX Core Constants

This module defines the standard constants used throughout the ROSIX interface.
"""

# Result codes
ROSIX_SUCCESS = 0
ROSIX_ERROR = -1
ROSIX_INVALID_HANDLE = -2
ROSIX_PERMISSION_DENIED = -3
ROSIX_NOT_FOUND = -4
ROSIX_ALREADY_EXISTS = -5
ROSIX_TIMEOUT = -6
ROSIX_INVALID_PARAM = -7
ROSIX_OUT_OF_MEMORY = -8
ROSIX_NOT_SUPPORTED = -9

# Resource access modes
ROSIX_READ_ONLY = "r"
ROSIX_WRITE_ONLY = "w"
ROSIX_READ_WRITE = "rw"
ROSIX_APPEND = "a"
ROSIX_CREATE = "c"
ROSIX_EXCLUSIVE = "x"

# Event types
ROSIX_EVENT_UPDATE = "update"
ROSIX_EVENT_DELETE = "delete"
ROSIX_EVENT_ERROR = "error"
ROSIX_EVENT_STATE_CHANGE = "state_change"

# Error messages mapping
ERROR_MESSAGES = {
    ROSIX_SUCCESS: "Success",
    ROSIX_ERROR: "General error",
    ROSIX_INVALID_HANDLE: "Invalid resource handle",
    ROSIX_PERMISSION_DENIED: "Permission denied",
    ROSIX_NOT_FOUND: "Resource not found",
    ROSIX_ALREADY_EXISTS: "Resource already exists",
    ROSIX_TIMEOUT: "Operation timeout",
    ROSIX_INVALID_PARAM: "Invalid parameter",
    ROSIX_OUT_OF_MEMORY: "Out of memory",
    ROSIX_NOT_SUPPORTED: "Operation not supported",
}
