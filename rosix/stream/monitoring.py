"""
ROSIX Stream Monitoring and Statistics

This module implements stream monitoring and statistics capabilities for ROSIX,
including performance metrics and buffer management.
"""

from typing import Optional
from ..core.types import ROSIX_Result
from .stream import ROSIX_Stream, ROSIX_StreamStats, _stream_registry


def rosix_stream_get_stats(stream: ROSIX_Stream) -> Optional[ROSIX_StreamStats]:
    """
    Get stream statistics.
    
    Args:
        stream: Stream to get statistics for
        
    Returns:
        Stream statistics or None if not found
    """
    if not stream:
        return None
    
    if stream.stream_id not in _stream_registry:
        return None
    
    # In a real implementation, this would return actual statistics
    # For now, return mock statistics
    return ROSIX_StreamStats(
        bytes_processed=1024,
        messages_processed=10,
        errors=0,
        avg_processing_time=50.0,
        throughput=100.0
    )


def rosix_stream_reset_stats(stream: ROSIX_Stream) -> ROSIX_Result:
    """
    Reset stream statistics.
    
    Args:
        stream: Stream to reset statistics for
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not stream:
        return ROSIX_Result.INVALID_PARAM
    
    if stream.stream_id not in _stream_registry:
        return ROSIX_Result.NOT_FOUND
    
    # In a real implementation, this would reset the statistics
    # For now, just return success
    return ROSIX_Result.SUCCESS


def rosix_stream_get_buffer_usage(stream: ROSIX_Stream) -> int:
    """
    Get stream buffer usage.
    
    Args:
        stream: Stream to check
        
    Returns:
        Buffer usage percentage (0-100), -1 on error
    """
    if not stream:
        return -1
    
    if stream.stream_id not in _stream_registry:
        return -1
    
    # In a real implementation, this would return actual buffer usage
    # For now, return mock usage
    return 25  # 25% usage
