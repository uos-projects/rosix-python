"""
ROSIX Core Resource Operations

This module implements the core resource operations for ROSIX.
"""

import time
from typing import Optional, Union, Any
from .types import (
    ResourceHandle, ResourceDescriptor, ResourceContext, ROSIX_Result,
    get_next_handle, register_resource, unregister_resource, get_resource_context,
    set_last_error, get_last_error
)
from .constants import *
from .errors import (
    InvalidHandleError, PermissionDeniedError, ResourceNotFoundError,
    ResourceExistsError, InvalidParameterError, NotSupportedError
)


def open(uri: str, mode: str) -> ResourceHandle:
    """
    Open or create a resource reference.
    
    Args:
        uri: Resource URI (e.g., "sensor://temperature/room1")
        mode: Access mode (r, w, rw, a, c, x)
        
    Returns:
        Resource handle on success
        
    Raises:
        InvalidParameterError: If URI or mode is invalid
        ResourceNotFoundError: If resource doesn't exist and mode doesn't create
        PermissionDeniedError: If access is denied
    """
    if not uri:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        raise InvalidParameterError("URI cannot be empty")
    
    if not mode:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        raise InvalidParameterError("Mode cannot be empty")
    
    # Validate mode
    valid_modes = {ROSIX_READ_ONLY, ROSIX_WRITE_ONLY, ROSIX_READ_WRITE, 
                   ROSIX_APPEND, ROSIX_CREATE, ROSIX_EXCLUSIVE}
    if mode not in valid_modes:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        raise InvalidParameterError(f"Invalid mode: {mode}")
    
    # Parse URI to extract resource information
    try:
        # Simple URI parsing - in a real implementation, this would be more sophisticated
        if "://" not in uri:
            set_last_error(ROSIX_Result.INVALID_PARAM)
            raise InvalidParameterError(f"Invalid URI format: {uri}")
        
        scheme, path = uri.split("://", 1)
        resource_type = scheme
        resource_name = path.split("/")[-1] if "/" in path else path
        
    except Exception:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        raise InvalidParameterError(f"Invalid URI format: {uri}")
    
    # Create resource descriptor
    descriptor = ResourceDescriptor(
        uri=uri,
        type=resource_type,
        name=resource_name,
        metadata="{}"  # Empty JSON metadata
    )
    
    # Create resource context
    handle = get_next_handle()
    context = ResourceContext(
        handle=handle,
        uri=uri,
        mode=mode,
        descriptor=descriptor
    )
    
    # Register the resource
    register_resource(context)
    
    set_last_error(ROSIX_Result.SUCCESS)
    return handle


def close(handle: ResourceHandle) -> ROSIX_Result:
    """
    Close a resource handle and release associated resources.
    
    Args:
        handle: Resource handle to close
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    context = get_resource_context(handle)
    if not context:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    if not context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    # Close the resource
    context.is_open = False
    
    # Unregister the resource
    unregister_resource(handle)
    
    set_last_error(ROSIX_Result.SUCCESS)
    return ROSIX_Result.SUCCESS


def read(handle: ResourceHandle, size: int) -> bytes:
    """
    Read data from a resource.
    
    Args:
        handle: Resource handle
        size: Maximum number of bytes to read
        
    Returns:
        Data read from the resource
        
    Raises:
        InvalidHandleError: If handle is invalid
        PermissionDeniedError: If resource is not readable
    """
    context = get_resource_context(handle)
    if not context or not context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        raise InvalidHandleError(handle)
    
    # Check if resource is readable
    if context.mode not in {ROSIX_READ_ONLY, ROSIX_READ_WRITE}:
        set_last_error(ROSIX_Result.PERMISSION_DENIED)
        raise PermissionDeniedError("read")
    
    # Update last accessed time
    context.last_accessed = time.time()
    
    # In a real implementation, this would read from the actual resource
    # For now, return empty data
    set_last_error(ROSIX_Result.SUCCESS)
    return b""


def write(handle: ResourceHandle, data: Union[bytes, str]) -> int:
    """
    Write data to a resource.
    
    Args:
        handle: Resource handle
        data: Data to write
        
    Returns:
        Number of bytes written on success
        
    Raises:
        InvalidHandleError: If handle is invalid
        PermissionDeniedError: If resource is not writable
    """
    context = get_resource_context(handle)
    if not context or not context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        raise InvalidHandleError(handle)
    
    # Check if resource is writable
    if context.mode not in {ROSIX_WRITE_ONLY, ROSIX_READ_WRITE, ROSIX_APPEND}:
        set_last_error(ROSIX_Result.PERMISSION_DENIED)
        raise PermissionDeniedError("write")
    
    # Convert string to bytes if necessary
    if isinstance(data, str):
        data = data.encode('utf-8')
    
    # Update last accessed time
    context.last_accessed = time.time()
    
    # In a real implementation, this would write to the actual resource
    # For now, return the size of data that would be written
    bytes_written = len(data)
    
    set_last_error(ROSIX_Result.SUCCESS)
    return bytes_written


def getattr(handle: ResourceHandle, key: str) -> str:
    """
    Get a resource attribute value.
    
    Args:
        handle: Resource handle
        key: Attribute key
        
    Returns:
        Attribute value
        
    Raises:
        InvalidHandleError: If handle is invalid
        InvalidParameterError: If key is invalid
    """
    context = get_resource_context(handle)
    if not context or not context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        raise InvalidHandleError(handle)
    
    if not key:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        raise InvalidParameterError("Key cannot be empty")
    
    # Update last accessed time
    context.last_accessed = time.time()
    
    # Get attribute from context
    value = context.attributes.get(key, "")
    
    set_last_error(ROSIX_Result.SUCCESS)
    return value


def setattr(handle: ResourceHandle, key: str, value: str) -> ROSIX_Result:
    """
    Set a resource attribute value.
    
    Args:
        handle: Resource handle
        key: Attribute key
        value: Attribute value to set
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    context = get_resource_context(handle)
    if not context or not context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    if not key:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        return ROSIX_Result.INVALID_PARAM
    
    # Update last accessed time
    context.last_accessed = time.time()
    
    # Set attribute in context
    context.attributes[key] = value
    
    set_last_error(ROSIX_Result.SUCCESS)
    return ROSIX_Result.SUCCESS


def invoke(handle: ResourceHandle, action: str, args: str = "{}") -> ROSIX_Result:
    """
    Invoke an action on a resource.
    
    Args:
        handle: Resource handle
        action: Action name to invoke
        args: JSON-formatted arguments
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    context = get_resource_context(handle)
    if not context or not context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    if not action:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        return ROSIX_Result.INVALID_PARAM
    
    # Update last accessed time
    context.last_accessed = time.time()
    
    # In a real implementation, this would invoke the actual action
    # For now, just return success
    
    set_last_error(ROSIX_Result.SUCCESS)
    return ROSIX_Result.SUCCESS


def subscribe(handle: ResourceHandle, event: str, callback: Any, userdata: Any = None) -> ROSIX_Result:
    """
    Subscribe to resource events.
    
    Args:
        handle: Resource handle
        event: Event type to subscribe to
        callback: Callback function to invoke on event
        userdata: User data passed to callback
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    context = get_resource_context(handle)
    if not context or not context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    if not event:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        return ROSIX_Result.INVALID_PARAM
    
    if not callback:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        return ROSIX_Result.INVALID_PARAM
    
    # Add callback to context
    if event not in context.callbacks:
        context.callbacks[event] = []
    
    context.callbacks[event].append(callback)
    
    set_last_error(ROSIX_Result.SUCCESS)
    return ROSIX_Result.SUCCESS


def unsubscribe(handle: ResourceHandle, event: str) -> ROSIX_Result:
    """
    Unsubscribe from resource events.
    
    Args:
        handle: Resource handle
        event: Event type to unsubscribe from
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    context = get_resource_context(handle)
    if not context or not context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    if not event:
        set_last_error(ROSIX_Result.INVALID_PARAM)
        return ROSIX_Result.INVALID_PARAM
    
    # Remove callbacks for event
    if event in context.callbacks:
        del context.callbacks[event]
    
    set_last_error(ROSIX_Result.SUCCESS)
    return ROSIX_Result.SUCCESS


def link(parent: ResourceHandle, child: ResourceHandle) -> ROSIX_Result:
    """
    Create a hierarchical link between resources.
    
    Args:
        parent: Parent resource handle
        child: Child resource handle
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    parent_context = get_resource_context(parent)
    child_context = get_resource_context(child)
    
    if not parent_context or not parent_context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    if not child_context or not child_context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    # In a real implementation, this would create the hierarchical link
    # For now, just return success
    
    set_last_error(ROSIX_Result.SUCCESS)
    return ROSIX_Result.SUCCESS


def unlink(parent: ResourceHandle, child: ResourceHandle) -> ROSIX_Result:
    """
    Remove a hierarchical link between resources.
    
    Args:
        parent: Parent resource handle
        child: Child resource handle
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    parent_context = get_resource_context(parent)
    child_context = get_resource_context(child)
    
    if not parent_context or not parent_context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    if not child_context or not child_context.is_open:
        set_last_error(ROSIX_Result.INVALID_HANDLE)
        return ROSIX_Result.INVALID_HANDLE
    
    # In a real implementation, this would remove the hierarchical link
    # For now, just return success
    
    set_last_error(ROSIX_Result.SUCCESS)
    return ROSIX_Result.SUCCESS


def is_valid_handle(handle: ResourceHandle) -> bool:
    """
    Check if a resource handle is valid.
    
    Args:
        handle: Resource handle to check
        
    Returns:
        True if valid, False if invalid
    """
    context = get_resource_context(handle)
    return context is not None and context.is_open
