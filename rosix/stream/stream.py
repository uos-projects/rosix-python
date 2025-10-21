"""
ROSIX Stream Core

This module implements the core streaming functionality for ROSIX,
including stream creation, configuration, and basic operations.
"""

import time
import uuid
from typing import Callable, Dict, List, Optional, Any
from dataclasses import dataclass, field
from ..core.types import ResourceHandle, ROSIX_Result, ROSIX_Callback
from ..core.errors import InvalidHandleError, InvalidParameterError


# Type alias for stream processor function
ROSIX_StreamProcessor = Callable[[bytes, int, Any], None]


@dataclass
class ROSIX_Stream:
    """Stream configuration structure."""
    source: ResourceHandle
    process: ROSIX_StreamProcessor
    context: Any = None
    buffer_size: int = 1024
    max_retries: int = 3
    timeout_ms: int = 5000
    is_active: bool = False
    stream_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    
    def __post_init__(self):
        """Validate stream configuration after initialization."""
        if self.buffer_size <= 0:
            raise ValueError("Buffer size must be positive")
        if self.max_retries < 0:
            raise ValueError("Max retries must be non-negative")
        if self.timeout_ms <= 0:
            raise ValueError("Timeout must be positive")


@dataclass
class ROSIX_StreamStats:
    """Stream statistics structure."""
    bytes_processed: int = 0
    messages_processed: int = 0
    errors: int = 0
    avg_processing_time: float = 0.0  # Average processing time in ms
    throughput: float = 0.0  # Throughput in bytes/second
    
    def __post_init__(self):
        """Validate stream stats after initialization."""
        if self.bytes_processed < 0:
            raise ValueError("Bytes processed must be non-negative")
        if self.messages_processed < 0:
            raise ValueError("Messages processed must be non-negative")
        if self.errors < 0:
            raise ValueError("Errors must be non-negative")
        if self.avg_processing_time < 0:
            raise ValueError("Average processing time must be non-negative")
        if self.throughput < 0:
            raise ValueError("Throughput must be non-negative")


# Global stream registry
_stream_registry: Dict[str, ROSIX_Stream] = {}


def rosix_stream_open(source: ResourceHandle, stream: ROSIX_Stream) -> ROSIX_Result:
    """
    Open a stream from a resource source.
    
    Args:
        source: Source resource handle
        stream: Stream configuration structure
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not source:
        return ROSIX_Result.INVALID_HANDLE
    
    if not stream or not stream.process:
        return ROSIX_Result.INVALID_PARAM
    
    try:
        # Set source handle
        stream.source = source
        
        # Store stream in registry
        _stream_registry[stream.stream_id] = stream
        
        return ROSIX_Result.SUCCESS
        
    except Exception:
        return ROSIX_Result.INVALID_PARAM


def rosix_stream_subscribe(stream: ROSIX_Stream, callback: ROSIX_Callback) -> ROSIX_Result:
    """
    Subscribe to stream events.
    
    Args:
        stream: Stream to subscribe to
        callback: Callback function for stream events
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not stream or not callback:
        return ROSIX_Result.INVALID_PARAM
    
    if stream.stream_id not in _stream_registry:
        return ROSIX_Result.NOT_FOUND
    
    # In a real implementation, this would set up the subscription
    # For now, just return success
    return ROSIX_Result.SUCCESS


def rosix_stream_unsubscribe(stream: ROSIX_Stream) -> ROSIX_Result:
    """
    Unsubscribe from stream events.
    
    Args:
        stream: Stream to unsubscribe from
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not stream:
        return ROSIX_Result.INVALID_PARAM
    
    if stream.stream_id not in _stream_registry:
        return ROSIX_Result.NOT_FOUND
    
    # In a real implementation, this would remove the subscription
    # For now, just return success
    return ROSIX_Result.SUCCESS


def rosix_stream_close(stream: ROSIX_Stream) -> ROSIX_Result:
    """
    Close a stream and release resources.
    
    Args:
        stream: Stream to close
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not stream:
        return ROSIX_Result.INVALID_PARAM
    
    if stream.stream_id not in _stream_registry:
        return ROSIX_Result.NOT_FOUND
    
    # Stop the stream if it's active
    if stream.is_active:
        stream.is_active = False
    
    # Remove from registry
    del _stream_registry[stream.stream_id]
    
    return ROSIX_Result.SUCCESS


def rosix_stream_is_active(stream: ROSIX_Stream) -> bool:
    """
    Check if stream is active.
    
    Args:
        stream: Stream to check
        
    Returns:
        True if active, False if not
    """
    if not stream:
        return False
    
    return stream.is_active
