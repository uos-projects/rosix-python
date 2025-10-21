"""
ROSIX Workflow Interface

This module implements the workflow orchestration interfaces for
complex multi-resource, multi-stage coordination in ROSIX.
"""

from .workflow import *
from .execution import *
from .monitoring import *
from .persistence import *

__all__ = [
    # Workflow structures
    "ROSIX_Task",
    "ROSIX_Workflow",
    "ROSIX_WorkflowContext",
    "ROSIX_TaskResult",
    "ROSIX_WorkflowResult",
    "ROSIX_TaskExecutor",
    
    # Workflow management
    "rosix_workflow_create",
    "rosix_workflow_add_task",
    "rosix_workflow_remove_task",
    "rosix_workflow_update_task",
    
    # Workflow execution
    "rosix_workflow_start",
    "rosix_workflow_stop",
    "rosix_workflow_pause",
    "rosix_workflow_resume",
    
    # Monitoring and status
    "rosix_workflow_get_status",
    "rosix_workflow_get_result",
    "rosix_workflow_list_running",
    "rosix_workflow_get_history",
    
    # Dependencies and scheduling
    "rosix_workflow_validate_dependencies",
    "rosix_workflow_set_schedule",
    "rosix_workflow_get_schedule",
    
    # Persistence and import/export
    "rosix_workflow_save",
    "rosix_workflow_load",
    "rosix_workflow_export_json",
    "rosix_workflow_import_json",
    
    # Templates and reusability
    "rosix_workflow_create_template",
    "rosix_workflow_instantiate_template",
    "rosix_workflow_list_templates",
    
    # Utility functions
    "rosix_workflow_list",
    "rosix_workflow_get_info",
    "rosix_workflow_delete",
    "rosix_workflow_free",
    "rosix_workflow_free_result",
]
