"""
ROSIX Stream Interface

This module implements the streaming interfaces for real-time data processing
and event-driven computation in ROSIX.
"""

from .stream import *
from .processing import *
from .monitoring import *
from .persistence import *

__all__ = [
    # Stream structures
    "ROSIX_Stream",
    "ROSIX_StreamStats",
    "ROSIX_StreamProcessor",
    
    # Stream operations
    "rosix_stream_open",
    "rosix_stream_subscribe",
    "rosix_stream_unsubscribe",
    "rosix_stream_close",
    
    # Stream processing
    "rosix_stream_start",
    "rosix_stream_stop",
    "rosix_stream_pause",
    "rosix_stream_resume",
    
    # Filtering and transformation
    "rosix_stream_add_filter",
    "rosix_stream_add_transform",
    "rosix_stream_set_rate_limit",
    
    # Monitoring and statistics
    "rosix_stream_get_stats",
    "rosix_stream_reset_stats",
    "rosix_stream_is_active",
    "rosix_stream_get_buffer_usage",
    
    # Aggregation and batching
    "rosix_stream_aggregate",
    "rosix_stream_split",
    "rosix_stream_set_batch_size",
    
    # Persistence and recovery
    "rosix_stream_enable_persistence",
    "rosix_stream_disable_persistence",
    "rosix_stream_recover",
]
