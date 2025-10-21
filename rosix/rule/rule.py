"""
ROSIX Rule Engine Core

This module implements the core rule engine functionality for ROSIX,
including rule definition, management, and execution.
"""

import time
import uuid
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from ..core.types import ResourceHandle, ROSIX_Result
from ..core.errors import InvalidParameterError, ResourceNotFoundError


@dataclass
class ROSIX_Rule:
    """Rule structure defining condition-action pairs."""
    condition: str
    action: str
    priority: int = 1
    description: str = ""
    enabled: bool = True
    
    def __post_init__(self):
        """Validate rule after initialization."""
        if not self.condition:
            raise ValueError("Condition cannot be empty")
        if not self.action:
            raise ValueError("Action cannot be empty")
        if self.priority < 0:
            raise ValueError("Priority must be non-negative")


@dataclass
class ROSIX_RuleSet:
    """Rule set containing multiple rules."""
    name: str
    rules: List[ROSIX_Rule]
    description: str = ""
    enabled: bool = True
    
    def __post_init__(self):
        """Validate rule set after initialization."""
        if not self.name:
            raise ValueError("Rule set name cannot be empty")
        if not self.rules:
            raise ValueError("Rule set must contain at least one rule")


@dataclass
class ROSIX_RuleContext:
    """Rule execution context."""
    source: ResourceHandle
    event_type: str
    event_data: Optional[object] = None
    trigger_time: int = field(default_factory=lambda: int(time.time()))
    execution_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    
    def __post_init__(self):
        """Validate rule context after initialization."""
        if not self.event_type:
            raise ValueError("Event type cannot be empty")


@dataclass
class ROSIX_RuleResult:
    """Rule execution result."""
    success: bool
    message: str = ""
    action_taken: str = ""
    execution_time: int = field(default_factory=lambda: int(time.time()))
    result_code: ROSIX_Result = ROSIX_Result.SUCCESS
    
    def __post_init__(self):
        """Validate rule result after initialization."""
        if not self.message:
            raise ValueError("Message cannot be empty")


# Global rule registry
_rule_registry: Dict[str, ROSIX_RuleSet] = {}


def rosix_rule_define(name: str, rules: List[ROSIX_Rule]) -> ROSIX_Result:
    """
    Define a new rule set.
    
    Args:
        name: Rule set name
        rules: List of rules
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not name:
        return ROSIX_Result.INVALID_PARAM
    
    if not rules:
        return ROSIX_Result.INVALID_PARAM
    
    try:
        rule_set = ROSIX_RuleSet(
            name=name,
            rules=rules,
            description=f"Rule set: {name}",
            enabled=True
        )
        
        _rule_registry[name] = rule_set
        return ROSIX_Result.SUCCESS
        
    except Exception:
        return ROSIX_Result.INVALID_PARAM


def rosix_rule_enable(name: str) -> ROSIX_Result:
    """
    Enable a rule set.
    
    Args:
        name: Rule set name to enable
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not name:
        return ROSIX_Result.INVALID_PARAM
    
    if name not in _rule_registry:
        return ROSIX_Result.NOT_FOUND
    
    _rule_registry[name].enabled = True
    return ROSIX_Result.SUCCESS


def rosix_rule_disable(name: str) -> ROSIX_Result:
    """
    Disable a rule set.
    
    Args:
        name: Rule set name to disable
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not name:
        return ROSIX_Result.INVALID_PARAM
    
    if name not in _rule_registry:
        return ROSIX_Result.NOT_FOUND
    
    _rule_registry[name].enabled = False
    return ROSIX_Result.SUCCESS


def rosix_rule_delete(name: str) -> ROSIX_Result:
    """
    Delete a rule set.
    
    Args:
        name: Rule set name to delete
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not name:
        return ROSIX_Result.INVALID_PARAM
    
    if name not in _rule_registry:
        return ROSIX_Result.NOT_FOUND
    
    del _rule_registry[name]
    return ROSIX_Result.SUCCESS


def rosix_rule_list(max_rule_sets: int) -> List[str]:
    """
    List all available rule sets.
    
    Args:
        max_rule_sets: Maximum number of rule sets to return
        
    Returns:
        List of rule set names
    """
    return list(_rule_registry.keys())[:max_rule_sets]


def rosix_rule_get_info(name: str) -> Optional[ROSIX_RuleSet]:
    """
    Get rule set information.
    
    Args:
        name: Rule set name
        
    Returns:
        Rule set information or None if not found
    """
    if not name:
        return None
    
    return _rule_registry.get(name)


def rosix_rule_free(rule_set: ROSIX_RuleSet) -> None:
    """
    Free memory allocated for rule structures.
    
    Args:
        rule_set: Rule set to free
    """
    # In Python, memory is automatically managed by the garbage collector
    # This function is provided for API compatibility
    pass
