"""
ROSIX Rule Engine Interface

This module implements the rule-based programming interfaces for
conditional triggering and logical constraints in ROSIX.
"""

from .rule import *
from .execution import *
from .validation import *
from .persistence import *

__all__ = [
    # Rule structures
    "ROSIX_Rule",
    "ROSIX_RuleSet",
    "ROSIX_RuleContext",
    "ROSIX_RuleResult",
    
    # Rule management
    "rosix_rule_define",
    "rosix_rule_enable",
    "rosix_rule_disable",
    "rosix_rule_delete",
    
    # Rule execution
    "rosix_rule_execute",
    "rosix_rule_execute_specific",
    
    # Monitoring and statistics
    "rosix_rule_get_stats",
    "rosix_rule_get_history",
    
    # Validation and testing
    "rosix_rule_validate_condition",
    "rosix_rule_validate_action",
    "rosix_rule_test",
    
    # Persistence and import/export
    "rosix_rule_save",
    "rosix_rule_load",
    "rosix_rule_export_json",
    "rosix_rule_import_json",
    
    # Dependencies and conflicts
    "rosix_rule_check_conflicts",
    "rosix_rule_set_dependencies",
    "rosix_rule_get_dependencies",
    
    # Utility functions
    "rosix_rule_list",
    "rosix_rule_get_info",
    "rosix_rule_free",
]
