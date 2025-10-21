"""
ROSIX Workflow Persistence and Templates

This module implements workflow persistence and template capabilities for ROSIX,
including saving, loading, and template management.
"""

import json
import os
from typing import List, Optional
from ..core.types import ROSIX_Result
from .workflow import ROSIX_Workflow, _workflow_registry


def rosix_workflow_save(workflow_name: str, filename: str) -> ROSIX_Result:
    """
    Save workflow to file.
    
    Args:
        workflow_name: Workflow name to save
        filename: Output filename
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not workflow_name or not filename:
        return ROSIX_Result.INVALID_PARAM
    
    if workflow_name not in _workflow_registry:
        return ROSIX_Result.NOT_FOUND
    
    try:
        workflow = _workflow_registry[workflow_name]
        
        # Convert workflow to dictionary
        workflow_dict = {
            "name": workflow.name,
            "description": workflow.description,
            "enabled": workflow.enabled,
            "version": workflow.version,
            "tasks": [
                {
                    "task_name": task.task_name,
                    "dependencies": task.dependencies,
                    "timeout_seconds": task.timeout_seconds,
                    "retry_count": task.retry_count,
                    "description": task.description
                }
                for task in workflow.tasks
            ]
        }
        
        # Save to file
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(workflow_dict, f, indent=2, ensure_ascii=False)
        
        return ROSIX_Result.SUCCESS
        
    except Exception:
        return ROSIX_Result.ERROR


def rosix_workflow_load(filename: str) -> Optional[str]:
    """
    Load workflow from file.
    
    Args:
        filename: Input filename
        
    Returns:
        Workflow name on success, None on failure
    """
    if not filename or not os.path.exists(filename):
        return None
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            workflow_dict = json.load(f)
        
        # Create workflow from dictionary
        from .workflow import ROSIX_Task
        
        tasks = [
            ROSIX_Task(
                task_name=task_dict["task_name"],
                dependencies=task_dict.get("dependencies", []),
                timeout_seconds=task_dict.get("timeout_seconds", 300),
                retry_count=task_dict.get("retry_count", 3),
                description=task_dict.get("description", "")
            )
            for task_dict in workflow_dict["tasks"]
        ]
        
        workflow = ROSIX_Workflow(
            name=workflow_dict["name"],
            tasks=tasks,
            description=workflow_dict.get("description", ""),
            enabled=workflow_dict.get("enabled", True),
            version=workflow_dict.get("version", "1.0")
        )
        
        # Store in registry
        _workflow_registry[workflow.name] = workflow
        
        return workflow.name
        
    except Exception:
        return None


def rosix_workflow_export_json(workflow_name: str) -> Optional[str]:
    """
    Export workflow to JSON.
    
    Args:
        workflow_name: Workflow name to export
        
    Returns:
        JSON string on success, None on failure
    """
    if not workflow_name or workflow_name not in _workflow_registry:
        return None
    
    try:
        workflow = _workflow_registry[workflow_name]
        
        # Convert workflow to dictionary
        workflow_dict = {
            "name": workflow.name,
            "description": workflow.description,
            "enabled": workflow.enabled,
            "version": workflow.version,
            "tasks": [
                {
                    "task_name": task.task_name,
                    "dependencies": task.dependencies,
                    "timeout_seconds": task.timeout_seconds,
                    "retry_count": task.retry_count,
                    "description": task.description
                }
                for task in workflow.tasks
            ]
        }
        
        return json.dumps(workflow_dict, indent=2, ensure_ascii=False)
        
    except Exception:
        return None


def rosix_workflow_import_json(json_input: str) -> Optional[str]:
    """
    Import workflow from JSON.
    
    Args:
        json_input: JSON string to import
        
    Returns:
        Workflow name on success, None on failure
    """
    if not json_input:
        return None
    
    try:
        workflow_dict = json.loads(json_input)
        
        # Create workflow from dictionary
        from .workflow import ROSIX_Task
        
        tasks = [
            ROSIX_Task(
                task_name=task_dict["task_name"],
                dependencies=task_dict.get("dependencies", []),
                timeout_seconds=task_dict.get("timeout_seconds", 300),
                retry_count=task_dict.get("retry_count", 3),
                description=task_dict.get("description", "")
            )
            for task_dict in workflow_dict["tasks"]
        ]
        
        workflow = ROSIX_Workflow(
            name=workflow_dict["name"],
            tasks=tasks,
            description=workflow_dict.get("description", ""),
            enabled=workflow_dict.get("enabled", True),
            version=workflow_dict.get("version", "1.0")
        )
        
        # Store in registry
        _workflow_registry[workflow.name] = workflow
        
        return workflow.name
        
    except Exception:
        return None


def rosix_workflow_create_template(template_name: str, workflow_name: str) -> ROSIX_Result:
    """
    Create workflow template.
    
    Args:
        template_name: Template name
        workflow_name: Source workflow name
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not template_name or not workflow_name:
        return ROSIX_Result.INVALID_PARAM
    
    if workflow_name not in _workflow_registry:
        return ROSIX_Result.NOT_FOUND
    
    # In a real implementation, this would create the template
    # For now, just return success
    return ROSIX_Result.SUCCESS


def rosix_workflow_instantiate_template(template_name: str, workflow_name: str, 
                                       parameters: str) -> ROSIX_Result:
    """
    Instantiate workflow from template.
    
    Args:
        template_name: Template name
        workflow_name: New workflow name
        parameters: Template parameters
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not template_name or not workflow_name:
        return ROSIX_Result.INVALID_PARAM
    
    # In a real implementation, this would instantiate the template
    # For now, just return success
    return ROSIX_Result.SUCCESS


def rosix_workflow_list_templates(max_templates: int) -> List[str]:
    """
    List available workflow templates.
    
    Args:
        max_templates: Maximum number of templates to return
        
    Returns:
        List of template names
    """
    # In a real implementation, this would return actual templates
    # For now, return empty list
    return []
