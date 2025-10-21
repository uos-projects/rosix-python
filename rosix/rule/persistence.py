"""
ROSIX Rule Persistence and Import/Export

This module implements rule persistence and import/export capabilities for ROSIX,
including saving, loading, and JSON import/export.
"""

import json
import os
from typing import Optional
from ..core.types import ROSIX_Result
from .rule import ROSIX_RuleSet, _rule_registry


def rosix_rule_save(rule_set_name: str, filename: str) -> ROSIX_Result:
    """
    Save rule set to file.
    
    Args:
        rule_set_name: Rule set name to save
        filename: Output filename
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not rule_set_name or not filename:
        return ROSIX_Result.INVALID_PARAM
    
    if rule_set_name not in _rule_registry:
        return ROSIX_Result.NOT_FOUND
    
    try:
        rule_set = _rule_registry[rule_set_name]
        
        # Convert rule set to dictionary
        rule_set_dict = {
            "name": rule_set.name,
            "description": rule_set.description,
            "enabled": rule_set.enabled,
            "rules": [
                {
                    "condition": rule.condition,
                    "action": rule.action,
                    "priority": rule.priority,
                    "description": rule.description,
                    "enabled": rule.enabled
                }
                for rule in rule_set.rules
            ]
        }
        
        # Save to file
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(rule_set_dict, f, indent=2, ensure_ascii=False)
        
        return ROSIX_Result.SUCCESS
        
    except Exception:
        return ROSIX_Result.ERROR


def rosix_rule_load(filename: str) -> Optional[str]:
    """
    Load rule set from file.
    
    Args:
        filename: Input filename
        
    Returns:
        Rule set name on success, None on failure
    """
    if not filename or not os.path.exists(filename):
        return None
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            rule_set_dict = json.load(f)
        
        # Create rule set from dictionary
        from .rule import ROSIX_Rule, ROSIX_RuleSet
        
        rules = [
            ROSIX_Rule(
                condition=rule_dict["condition"],
                action=rule_dict["action"],
                priority=rule_dict.get("priority", 1),
                description=rule_dict.get("description", ""),
                enabled=rule_dict.get("enabled", True)
            )
            for rule_dict in rule_set_dict["rules"]
        ]
        
        rule_set = ROSIX_RuleSet(
            name=rule_set_dict["name"],
            rules=rules,
            description=rule_set_dict.get("description", ""),
            enabled=rule_set_dict.get("enabled", True)
        )
        
        # Store in registry
        _rule_registry[rule_set.name] = rule_set
        
        return rule_set.name
        
    except Exception:
        return None


def rosix_rule_export_json(rule_set_name: str) -> Optional[str]:
    """
    Export rule set to JSON.
    
    Args:
        rule_set_name: Rule set name to export
        
    Returns:
        JSON string on success, None on failure
    """
    if not rule_set_name or rule_set_name not in _rule_registry:
        return None
    
    try:
        rule_set = _rule_registry[rule_set_name]
        
        # Convert rule set to dictionary
        rule_set_dict = {
            "name": rule_set.name,
            "description": rule_set.description,
            "enabled": rule_set.enabled,
            "rules": [
                {
                    "condition": rule.condition,
                    "action": rule.action,
                    "priority": rule.priority,
                    "description": rule.description,
                    "enabled": rule.enabled
                }
                for rule in rule_set.rules
            ]
        }
        
        return json.dumps(rule_set_dict, indent=2, ensure_ascii=False)
        
    except Exception:
        return None


def rosix_rule_import_json(json_input: str) -> Optional[str]:
    """
    Import rule set from JSON.
    
    Args:
        json_input: JSON string to import
        
    Returns:
        Rule set name on success, None on failure
    """
    if not json_input:
        return None
    
    try:
        rule_set_dict = json.loads(json_input)
        
        # Create rule set from dictionary
        from .rule import ROSIX_Rule, ROSIX_RuleSet
        
        rules = [
            ROSIX_Rule(
                condition=rule_dict["condition"],
                action=rule_dict["action"],
                priority=rule_dict.get("priority", 1),
                description=rule_dict.get("description", ""),
                enabled=rule_dict.get("enabled", True)
            )
            for rule_dict in rule_set_dict["rules"]
        ]
        
        rule_set = ROSIX_RuleSet(
            name=rule_set_dict["name"],
            rules=rules,
            description=rule_set_dict.get("description", ""),
            enabled=rule_set_dict.get("enabled", True)
        )
        
        # Store in registry
        _rule_registry[rule_set.name] = rule_set
        
        return rule_set.name
        
    except Exception:
        return None


def rosix_rule_check_conflicts(rule_set_name: str, max_conflicts: int) -> List[str]:
    """
    Check for rule conflicts.
    
    Args:
        rule_set_name: Rule set name to check
        max_conflicts: Maximum number of conflicts to return
        
    Returns:
        List of conflict descriptions
    """
    if not rule_set_name or rule_set_name not in _rule_registry:
        return []
    
    # In a real implementation, this would check for actual conflicts
    # For now, return empty list
    return []


def rosix_rule_set_dependencies(rule_set_name: str, dependencies: List[str]) -> ROSIX_Result:
    """
    Set rule dependencies.
    
    Args:
        rule_set_name: Rule set name
        dependencies: List of dependency rule set names
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not rule_set_name:
        return ROSIX_Result.INVALID_PARAM
    
    if rule_set_name not in _rule_registry:
        return ROSIX_Result.NOT_FOUND
    
    # In a real implementation, this would set the dependencies
    # For now, just return success
    return ROSIX_Result.SUCCESS


def rosix_rule_get_dependencies(rule_set_name: str, max_dependencies: int) -> List[str]:
    """
    Get rule dependencies.
    
    Args:
        rule_set_name: Rule set name
        max_dependencies: Maximum number of dependencies to return
        
    Returns:
        List of dependency names
    """
    if not rule_set_name or rule_set_name not in _rule_registry:
        return []
    
    # In a real implementation, this would return actual dependencies
    # For now, return empty list
    return []
