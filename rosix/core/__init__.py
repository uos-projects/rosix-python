"""
ROSIX Core Interface Implementation

This module implements the core ROSIX interfaces for basic resource operations,
similar to POSIX for resource-oriented computing.
"""

from .constants import *
from .types import *
from .resource import *
from .errors import *

__all__ = [
    # Constants
    "ROSIX_SUCCESS",
    "ROSIX_ERROR",
    "ROSIX_INVALID_HANDLE", 
    "ROSIX_PERMISSION_DENIED",
    "ROSIX_NOT_FOUND",
    "ROSIX_ALREADY_EXISTS",
    "ROSIX_TIMEOUT",
    "ROSIX_INVALID_PARAM",
    "ROSIX_OUT_OF_MEMORY",
    "ROSIX_NOT_SUPPORTED",
    
    "ROSIX_READ_ONLY",
    "ROSIX_WRITE_ONLY",
    "ROSIX_READ_WRITE", 
    "ROSIX_APPEND",
    "ROSIX_CREATE",
    "ROSIX_EXCLUSIVE",
    
    "ROSIX_EVENT_UPDATE",
    "ROSIX_EVENT_DELETE",
    "ROSIX_EVENT_ERROR",
    "ROSIX_EVENT_STATE_CHANGE",
    
    # Types
    "ROSIX_Result",
    "ResourceHandle",
    "ResourceDescriptor",
    "ROSIX_Callback",
    
    # Functions
    "open",
    "close", 
    "read",
    "write",
    "getattr",
    "setattr",
    "invoke",
    "subscribe",
    "unsubscribe",
    "link",
    "unlink",
    "get_last_error",
    "strerror",
    "is_valid_handle",
]
