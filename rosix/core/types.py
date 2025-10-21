"""
ROSIX Core Types

This module defines the core data types and structures used in ROSIX.
"""

from typing import Any, Callable, Optional, Union
from dataclasses import dataclass
from enum import IntEnum
import time


class ROSIX_Result(IntEnum):
    """ROSIX result codes."""
    SUCCESS = 0
    ERROR = -1
    INVALID_HANDLE = -2
    PERMISSION_DENIED = -3
    NOT_FOUND = -4
    ALREADY_EXISTS = -5
    TIMEOUT = -6
    INVALID_PARAM = -7
    OUT_OF_MEMORY = -8
    NOT_SUPPORTED = -9


# Type aliases for compatibility with C interface
ResourceHandle = int
ROSIX_Callback = Callable[[ResourceHandle, str, Any], None]


@dataclass
class ResourceDescriptor:
    """Resource descriptor containing metadata about a resource."""
    uri: str
    type: str
    name: str
    metadata: str = ""
    
    def __post_init__(self):
        """Validate the resource descriptor after initialization."""
        if not self.uri:
            raise ValueError("Resource URI cannot be empty")
        if not self.type:
            raise ValueError("Resource type cannot be empty")
        if not self.name:
            raise ValueError("Resource name cannot be empty")


@dataclass
class ResourceContext:
    """Internal resource context for tracking resource state."""
    handle: ResourceHandle
    uri: str
    mode: str
    descriptor: ResourceDescriptor
    created_at: float
    last_accessed: float
    callbacks: dict[str, list[ROSIX_Callback]]
    attributes: dict[str, str]
    is_open: bool = True
    
    def __post_init__(self):
        """Initialize the resource context."""
        self.created_at = time.time()
        self.last_accessed = time.time()
        self.callbacks = {}
        self.attributes = {}


# Global resource registry
_resource_registry: dict[ResourceHandle, ResourceContext] = {}
_next_handle: ResourceHandle = 1
_last_error: ROSIX_Result = ROSIX_Result.SUCCESS


def get_next_handle() -> ResourceHandle:
    """Get the next available resource handle."""
    global _next_handle
    handle = _next_handle
    _next_handle += 1
    return handle


def register_resource(context: ResourceContext) -> None:
    """Register a resource context in the global registry."""
    _resource_registry[context.handle] = context


def unregister_resource(handle: ResourceHandle) -> None:
    """Unregister a resource context from the global registry."""
    if handle in _resource_registry:
        del _resource_registry[handle]


def get_resource_context(handle: ResourceHandle) -> Optional[ResourceContext]:
    """Get the resource context for a given handle."""
    return _resource_registry.get(handle)


def set_last_error(error: ROSIX_Result) -> None:
    """Set the last error code."""
    global _last_error
    _last_error = error


def get_last_error() -> ROSIX_Result:
    """Get the last error code."""
    return _last_error
