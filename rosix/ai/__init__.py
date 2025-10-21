"""
ROSIX AI Interface

This module implements the AI agent interfaces for intent-driven and
semantic understanding capabilities in ROSIX.
"""

from .agent import *
from .planning import *
from .learning import *
from .communication import *

__all__ = [
    # AI Agent structures
    "ROSIX_Agent",
    "ROSIX_AgentContext", 
    "ROSIX_AgentResult",
    "ROSIX_AgentPlan",
    "ROSIX_AgentPlanStep",
    
    # Agent management
    "rosix_agent_create",
    "rosix_agent_delete",
    "rosix_agent_update",
    "rosix_agent_get_info",
    
    # Agent execution
    "rosix_agent_invoke",
    "rosix_agent_bind",
    "rosix_agent_unbind",
    "rosix_agent_get_bound_resources",
    
    # Planning and reasoning
    "rosix_agent_create_plan",
    "rosix_agent_execute_plan",
    "rosix_agent_get_plan_status",
    "rosix_agent_cancel_plan",
    
    # Learning and adaptation
    "rosix_agent_train",
    "rosix_agent_update_model",
    "rosix_agent_get_metrics",
    
    # Communication
    "rosix_agent_enable_communication",
    "rosix_agent_send_message",
    "rosix_agent_get_messages",
    
    # Monitoring and debugging
    "rosix_agent_enable_logging",
    "rosix_agent_get_logs",
    "rosix_agent_set_debug",
    
    # Utility functions
    "rosix_agent_list",
    "rosix_agent_get_capabilities",
    "rosix_agent_free",
    "rosix_agent_free_result",
    "rosix_agent_free_plan",
]
