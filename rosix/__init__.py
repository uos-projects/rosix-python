"""
ROSIX Python Implementation
Resource-Oriented System Interface for X

This package provides a Python implementation of the ROSIX interfaces,
enabling resource-oriented computing in human-machine-thing integrated systems.
"""

__version__ = "0.1.0"
__author__ = "UOS Project"
__email__ = "contact@uos-project.org"

# Import core interfaces
from .core import (
    # Result codes
    ROSIX_SUCCESS,
    ROSIX_ERROR,
    ROSIX_INVALID_HANDLE,
    ROSIX_PERMISSION_DENIED,
    ROSIX_NOT_FOUND,
    ROSIX_ALREADY_EXISTS,
    ROSIX_TIMEOUT,
    ROSIX_INVALID_PARAM,
    ROSIX_OUT_OF_MEMORY,
    ROSIX_NOT_SUPPORTED,
    
    # Access modes
    ROSIX_READ_ONLY,
    ROSIX_WRITE_ONLY,
    ROSIX_READ_WRITE,
    ROSIX_APPEND,
    ROSIX_CREATE,
    ROSIX_EXCLUSIVE,
    
    # Event types
    ROSIX_EVENT_UPDATE,
    ROSIX_EVENT_DELETE,
    ROSIX_EVENT_ERROR,
    ROSIX_EVENT_STATE_CHANGE,
    
    # Core functions
    open as rosix_open,
    close as rosix_close,
    read as rosix_read,
    write as rosix_write,
    getattr as rosix_getattr,
    setattr as rosix_setattr,
    invoke as rosix_invoke,
    subscribe as rosix_subscribe,
    unsubscribe as rosix_unsubscribe,
    link as rosix_link,
    unlink as rosix_unlink,
    get_last_error,
    strerror,
    is_valid_handle,
    
    # Data structures
    ResourceDescriptor,
    ResourceHandle,
    ROSIX_Result,
)

# Import specialized modules
from . import ai
from . import resource
from . import rule
from . import stream
from . import workflow

__all__ = [
    # Version info
    "__version__",
    "__author__",
    "__email__",
    
    # Result codes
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
    
    # Access modes
    "ROSIX_READ_ONLY",
    "ROSIX_WRITE_ONLY", 
    "ROSIX_READ_WRITE",
    "ROSIX_APPEND",
    "ROSIX_CREATE",
    "ROSIX_EXCLUSIVE",
    
    # Event types
    "ROSIX_EVENT_UPDATE",
    "ROSIX_EVENT_DELETE",
    "ROSIX_EVENT_ERROR",
    "ROSIX_EVENT_STATE_CHANGE",
    
    # Core functions
    "rosix_open",
    "rosix_close",
    "rosix_read",
    "rosix_write",
    "rosix_getattr",
    "rosix_setattr",
    "rosix_invoke",
    "rosix_subscribe",
    "rosix_unsubscribe",
    "rosix_link",
    "rosix_unlink",
    "get_last_error",
    "strerror",
    "is_valid_handle",
    
    # Data structures
    "ResourceDescriptor",
    "ResourceHandle",
    "ROSIX_Result",
    
    # Modules
    "ai",
    "resource", 
    "rule",
    "stream",
    "workflow",
]
