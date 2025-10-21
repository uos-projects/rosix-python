"""
ROSIX Workflow Core

This module implements the core workflow functionality for ROSIX,
including workflow definition, task management, and basic operations.
"""

import time
import uuid
from typing import Callable, Dict, List, Optional, Any
from dataclasses import dataclass, field
from ..core.types import ROSIX_Result
from ..core.errors import InvalidParameterError, ResourceNotFoundError


# Type alias for task executor function
ROSIX_TaskExecutor = Callable[[Any], ROSIX_Result]


@dataclass
class ROSIX_Task:
    """Task structure defining individual workflow tasks."""
    task_name: str
    dependencies: List[str] = field(default_factory=list)
    execute: Optional[ROSIX_TaskExecutor] = None
    context: Any = None
    timeout_seconds: int = 300
    retry_count: int = 3
    description: str = ""
    
    def __post_init__(self):
        """Validate task after initialization."""
        if not self.task_name:
            raise ValueError("Task name cannot be empty")
        if self.timeout_seconds <= 0:
            raise ValueError("Timeout must be positive")
        if self.retry_count < 0:
            raise ValueError("Retry count must be non-negative")


@dataclass
class ROSIX_Workflow:
    """Workflow structure containing multiple tasks."""
    name: str
    tasks: List[ROSIX_Task]
    description: str = ""
    enabled: bool = True
    version: str = "1.0"
    
    def __post_init__(self):
        """Validate workflow after initialization."""
        if not self.name:
            raise ValueError("Workflow name cannot be empty")
        if not self.tasks:
            raise ValueError("Workflow must contain at least one task")
        if not self.version:
            raise ValueError("Version cannot be empty")


@dataclass
class ROSIX_WorkflowContext:
    """Workflow execution context."""
    execution_id: str
    workflow_name: str
    start_time: int = field(default_factory=lambda: int(time.time()))
    end_time: int = 0
    status: str = "running"
    current_task: str = ""
    user_data: Any = None
    
    def __post_init__(self):
        """Validate workflow context after initialization."""
        if not self.execution_id:
            raise ValueError("Execution ID cannot be empty")
        if not self.workflow_name:
            raise ValueError("Workflow name cannot be empty")


@dataclass
class ROSIX_TaskResult:
    """Task execution result."""
    task_name: str
    result: ROSIX_Result
    message: str = ""
    start_time: int = field(default_factory=lambda: int(time.time()))
    end_time: int = field(default_factory=lambda: int(time.time()))
    retry_count: int = 0
    
    def __post_init__(self):
        """Validate task result after initialization."""
        if not self.task_name:
            raise ValueError("Task name cannot be empty")


@dataclass
class ROSIX_WorkflowResult:
    """Workflow execution result."""
    execution_id: str
    overall_result: ROSIX_Result
    task_results: List[ROSIX_TaskResult]
    total_duration: int = 0
    summary: str = ""
    
    def __post_init__(self):
        """Validate workflow result after initialization."""
        if not self.execution_id:
            raise ValueError("Execution ID cannot be empty")


# Global workflow registry
_workflow_registry: Dict[str, ROSIX_Workflow] = {}


def rosix_workflow_create(name: str) -> ROSIX_Result:
    """
    Create a new workflow.
    
    Args:
        name: Workflow name
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not name:
        return ROSIX_Result.INVALID_PARAM
    
    if name in _workflow_registry:
        return ROSIX_Result.ALREADY_EXISTS
    
    try:
        workflow = ROSIX_Workflow(
            name=name,
            tasks=[],
            description=f"Workflow: {name}",
            enabled=True,
            version="1.0"
        )
        
        _workflow_registry[name] = workflow
        return ROSIX_Result.SUCCESS
        
    except Exception:
        return ROSIX_Result.INVALID_PARAM


def rosix_workflow_add_task(workflow_name: str, task: ROSIX_Task) -> ROSIX_Result:
    """
    Add a task to a workflow.
    
    Args:
        workflow_name: Workflow name
        task: Task to add
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not workflow_name or not task:
        return ROSIX_Result.INVALID_PARAM
    
    if workflow_name not in _workflow_registry:
        return ROSIX_Result.NOT_FOUND
    
    try:
        _workflow_registry[workflow_name].tasks.append(task)
        return ROSIX_Result.SUCCESS
        
    except Exception:
        return ROSIX_Result.INVALID_PARAM


def rosix_workflow_remove_task(workflow_name: str, task_name: str) -> ROSIX_Result:
    """
    Remove a task from a workflow.
    
    Args:
        workflow_name: Workflow name
        task_name: Task name to remove
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not workflow_name or not task_name:
        return ROSIX_Result.INVALID_PARAM
    
    if workflow_name not in _workflow_registry:
        return ROSIX_Result.NOT_FOUND
    
    try:
        workflow = _workflow_registry[workflow_name]
        workflow.tasks = [task for task in workflow.tasks if task.task_name != task_name]
        return ROSIX_Result.SUCCESS
        
    except Exception:
        return ROSIX_Result.INVALID_PARAM


def rosix_workflow_update_task(workflow_name: str, task_name: str, task: ROSIX_Task) -> ROSIX_Result:
    """
    Update a task in a workflow.
    
    Args:
        workflow_name: Workflow name
        task_name: Task name to update
        task: Updated task definition
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not workflow_name or not task_name or not task:
        return ROSIX_Result.INVALID_PARAM
    
    if workflow_name not in _workflow_registry:
        return ROSIX_Result.NOT_FOUND
    
    try:
        workflow = _workflow_registry[workflow_name]
        for i, existing_task in enumerate(workflow.tasks):
            if existing_task.task_name == task_name:
                workflow.tasks[i] = task
                return ROSIX_Result.SUCCESS
        
        return ROSIX_Result.NOT_FOUND
        
    except Exception:
        return ROSIX_Result.INVALID_PARAM


def rosix_workflow_list(max_workflows: int) -> List[str]:
    """
    List all available workflows.
    
    Args:
        max_workflows: Maximum number of workflows to return
        
    Returns:
        List of workflow names
    """
    return list(_workflow_registry.keys())[:max_workflows]


def rosix_workflow_get_info(workflow_name: str) -> Optional[ROSIX_Workflow]:
    """
    Get workflow information.
    
    Args:
        workflow_name: Workflow name
        
    Returns:
        Workflow information or None if not found
    """
    if not workflow_name:
        return None
    
    return _workflow_registry.get(workflow_name)


def rosix_workflow_delete(workflow_name: str) -> ROSIX_Result:
    """
    Delete a workflow.
    
    Args:
        workflow_name: Workflow name to delete
        
    Returns:
        ROSIX_SUCCESS on success, error code on failure
    """
    if not workflow_name:
        return ROSIX_Result.INVALID_PARAM
    
    if workflow_name not in _workflow_registry:
        return ROSIX_Result.NOT_FOUND
    
    del _workflow_registry[workflow_name]
    return ROSIX_Result.SUCCESS


def rosix_workflow_free(workflow: ROSIX_Workflow) -> None:
    """
    Free memory allocated for workflow structures.
    
    Args:
        workflow: Workflow to free
    """
    # In Python, memory is automatically managed by the garbage collector
    # This function is provided for API compatibility
    pass


def rosix_workflow_free_result(result: ROSIX_WorkflowResult) -> None:
    """
    Free memory allocated for workflow result structures.
    
    Args:
        result: Workflow result to free
    """
    # In Python, memory is automatically managed by the garbage collector
    # This function is provided for API compatibility
    pass
