"""
ROSIX Resource Space Interface

This module implements the ResourceSpace interfaces for spatial, temporal,
and semantic context management in ROSIX.
"""

from .spatial import *
from .temporal import *
from .semantic import *
from .context import *
from .queries import *

__all__ = [
    # Spatial context
    "SpatialContext",
    "rosix_update_spatial",
    "rosix_get_spatial_history",
    "rosix_calculate_distance",
    "rosix_is_adjacent",
    
    # Temporal context
    "TemporalContext", 
    "rosix_update_temporal",
    "rosix_get_temporal_history",
    
    # Semantic profile
    "SemanticProfile",
    "rosix_update_semantic",
    
    # Resource reference
    "ResourceRef",
    "rosix_resolve",
    "rosix_free_resource_ref",
    
    # Topology and queries
    "rosix_query_topology",
    "rosix_query_spatial_range",
    "rosix_query_by_type",
    "rosix_query_by_capability",
    
    # Snapshots
    "rosix_create_snapshot",
    "rosix_restore_snapshot",
]
