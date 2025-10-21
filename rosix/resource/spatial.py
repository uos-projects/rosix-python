"""
ROSIX Spatial Context Management

This module implements spatial context management for ROSIX resources,
including 3D positioning, orientation, and spatial queries.
"""

import math
import time
from typing import List, Optional, Tuple
from dataclasses import dataclass
from ..core.types import ResourceHandle, ROSIX_Result
from ..core.errors import InvalidHandleError, InvalidParameterError


@dataclass
class SpatialContext:
    """Spatial context representing 3D position and orientation."""
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    orientation: Tuple[float, float, float] = (0.0, 0.0, 0.0)  # roll, pitch, yaw
    accuracy: float = 1.0  # Position accuracy in meters
    coordinate_system: str = "WGS84"  # Coordinate system identifier
    
    def __post_init__(self):
        """Validate spatial context after initialization."""
        if self.accuracy < 0:
            raise ValueError("Accuracy must be non-negative")
        if not self.coordinate_system:
            raise ValueError("Coordinate system cannot be empty")


def rosix_update_spatial(handle: ResourceHandle, ctx: SpatialContext) -> ROSIX_Result:
    """
    Update spatial context for a resource.
    
    Args:
        handle: Resource handle
        ctx: New spatial context
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    from ..core.resource import get_resource_context
    
    context = get_resource_context(handle)
    if not context:
        return ROSIX_Result.INVALID_HANDLE
    
    # Validate spatial context
    try:
        # In a real implementation, this would update the spatial context
        # For now, we'll store it in the resource attributes
        context.attributes["spatial_x"] = str(ctx.x)
        context.attributes["spatial_y"] = str(ctx.y)
        context.attributes["spatial_z"] = str(ctx.z)
        context.attributes["spatial_roll"] = str(ctx.orientation[0])
        context.attributes["spatial_pitch"] = str(ctx.orientation[1])
        context.attributes["spatial_yaw"] = str(ctx.orientation[2])
        context.attributes["spatial_accuracy"] = str(ctx.accuracy)
        context.attributes["spatial_coordinate_system"] = ctx.coordinate_system
        
    except Exception:
        return ROSIX_Result.INVALID_PARAM
    
    return ROSIX_Result.SUCCESS


def rosix_get_spatial_history(handle: ResourceHandle, start_time: int, 
                            end_time: int, max_contexts: int) -> List[SpatialContext]:
    """
    Get historical spatial context for a resource.
    
    Args:
        handle: Resource handle
        start_time: Start time for history query
        end_time: End time for history query
        max_contexts: Maximum number of contexts to return
        
    Returns:
        List of historical spatial contexts
    """
    from ..core.resource import get_resource_context
    
    context = get_resource_context(handle)
    if not context:
        return []
    
    # In a real implementation, this would query historical data
    # For now, return empty list
    return []


def rosix_calculate_distance(handle1: ResourceHandle, handle2: ResourceHandle) -> float:
    """
    Calculate spatial distance between two resources.
    
    Args:
        handle1: First resource handle
        handle2: Second resource handle
        
    Returns:
        Distance in meters, -1.0 on error
    """
    from ..core.resource import get_resource_context
    
    context1 = get_resource_context(handle1)
    context2 = get_resource_context(handle2)
    
    if not context1 or not context2:
        return -1.0
    
    # Get spatial coordinates from attributes
    try:
        x1 = float(context1.attributes.get("spatial_x", "0"))
        y1 = float(context1.attributes.get("spatial_y", "0"))
        z1 = float(context1.attributes.get("spatial_z", "0"))
        
        x2 = float(context2.attributes.get("spatial_x", "0"))
        y2 = float(context2.attributes.get("spatial_y", "0"))
        z2 = float(context2.attributes.get("spatial_z", "0"))
        
        # Calculate Euclidean distance
        distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)
        return distance
        
    except (ValueError, KeyError):
        return -1.0


def rosix_is_adjacent(handle1: ResourceHandle, handle2: ResourceHandle, 
                     threshold: float) -> bool:
    """
    Check if two resources are spatially adjacent.
    
    Args:
        handle1: First resource handle
        handle2: Second resource handle
        threshold: Adjacency threshold in meters
        
    Returns:
        True if adjacent, False if not
    """
    distance = rosix_calculate_distance(handle1, handle2)
    if distance < 0:
        return False
    
    return distance <= threshold
