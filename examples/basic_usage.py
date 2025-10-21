#!/usr/bin/env python3
"""
ROSIX Python Basic Usage Example

This example demonstrates basic usage of the ROSIX Python interface
for resource-oriented computing.
"""

import rosix
from rosix.resource import SpatialContext, TemporalContext, SemanticProfile


def main():
    """Main function demonstrating basic ROSIX usage."""
    print("=== ROSIX Python Basic Usage Example ===\n")
    
    # 1. Core Resource Operations
    print("1. Core Resource Operations")
    print("-" * 30)
    
    # Open a sensor resource
    print("Opening sensor resource...")
    handle = rosix.rosix_open("sensor://temperature/room1", "r")
    print(f"Resource handle: {handle}")
    
    # Check if handle is valid
    print(f"Resource is valid: {rosix.is_valid_handle(handle)}")
    
    # Set resource attributes
    print("Setting resource attributes...")
    rosix.rosix_setattr(handle, "unit", "celsius")
    rosix.rosix_setattr(handle, "location", "room1")
    
    # Get resource attributes
    unit = rosix.rosix_getattr(handle, "unit")
    location = rosix.rosix_getattr(handle, "location")
    print(f"Unit: {unit}, Location: {location}")
    
    # Read data from resource
    print("Reading data from resource...")
    data = rosix.rosix_read(handle, 1024)
    print(f"Data read: {data}")
    
    # Invoke an action on the resource
    print("Invoking action on resource...")
    result = rosix.rosix_invoke(handle, "get_temperature", '{"unit": "celsius"}')
    print(f"Action result: {result}")
    
    # Close the resource
    print("Closing resource...")
    rosix.rosix_close(handle)
    print(f"Resource is valid after close: {rosix.is_valid_handle(handle)}")
    
    print()
    
    # 2. Spatial Context Management
    print("2. Spatial Context Management")
    print("-" * 30)
    
    # Create spatial context
    spatial_ctx = SpatialContext(
        x=10.5, y=20.3, z=1.8,
        orientation=(0.0, 0.0, 45.0),  # roll, pitch, yaw
        accuracy=0.1,
        coordinate_system="WGS84"
    )
    
    print(f"Spatial context: x={spatial_ctx.x}, y={spatial_ctx.y}, z={spatial_ctx.z}")
    print(f"Orientation: {spatial_ctx.orientation}")
    print(f"Accuracy: {spatial_ctx.accuracy}m")
    
    # Open a resource and update spatial context
    handle = rosix.rosix_open("sensor://temperature/room1", "rw")
    result = rosix.resource.rosix_update_spatial(handle, spatial_ctx)
    print(f"Spatial context update result: {result}")
    
    rosix.rosix_close(handle)
    
    print()
    
    # 3. Temporal Context Management
    print("3. Temporal Context Management")
    print("-" * 30)
    
    # Create temporal context
    temporal_ctx = TemporalContext(
        timestamp=1234567890,
        state="active",
        trend="stable",
        confidence=0.95,
        prediction="Temperature will remain stable"
    )
    
    print(f"Temporal context: state={temporal_ctx.state}, trend={temporal_ctx.trend}")
    print(f"Confidence: {temporal_ctx.confidence}")
    print(f"Prediction: {temporal_ctx.prediction}")
    
    # Update temporal context
    handle = rosix.rosix_open("sensor://temperature/room1", "rw")
    result = rosix.resource.rosix_update_temporal(handle, temporal_ctx)
    print(f"Temporal context update result: {result}")
    
    rosix.rosix_close(handle)
    
    print()
    
    # 4. Semantic Profile Management
    print("4. Semantic Profile Management")
    print("-" * 30)
    
    # Create semantic profile
    semantic_profile = SemanticProfile(
        type="temperature_sensor",
        capabilities='["temperature_measurement", "data_logging"]',
        ontology_uri="http://example.com/ontology#TemperatureSensor",
        version="2.0",
        manufacturer="Acme Corp",
        model="TempSense-2000"
    )
    
    print(f"Semantic profile: type={semantic_profile.type}")
    print(f"Capabilities: {semantic_profile.capabilities}")
    print(f"Manufacturer: {semantic_profile.manufacturer}")
    print(f"Model: {semantic_profile.model}")
    
    # Update semantic profile
    handle = rosix.rosix_open("sensor://temperature/room1", "rw")
    result = rosix.resource.rosix_update_semantic(handle, semantic_profile)
    print(f"Semantic profile update result: {result}")
    
    rosix.rosix_close(handle)
    
    print()
    
    # 5. AI Agent Integration
    print("5. AI Agent Integration")
    print("-" * 30)
    
    # Create an AI agent
    agent = rosix.ai.ROSIX_Agent(
        model_uri="gpt-3.5-turbo",
        prompt="You are a temperature monitoring assistant.",
        capabilities='["temperature_analysis", "alert_generation"]',
        version="1.0",
        max_tokens=500,
        temperature=0.7
    )
    
    print(f"Created AI agent with model: {agent.model_uri}")
    print(f"Agent prompt: {agent.prompt}")
    print(f"Agent capabilities: {agent.capabilities}")
    
    # Create agent in the system
    result = rosix.ai.rosix_agent_create(agent)
    print(f"Agent creation result: {result}")
    
    # List agents
    agents = rosix.ai.rosix_agent_list(10)
    print(f"Available agents: {agents}")
    
    if agents:
        agent_id = agents[0]
        
        # Create execution context
        context = rosix.ai.ROSIX_AgentContext(
            session_id="example_session",
            user_id="user123",
            intent="What is the current temperature?"
        )
        
        # Invoke agent
        result = rosix.ai.rosix_agent_invoke(agent_id, context)
        if result:
            print(f"Agent response: {result.response}")
            print(f"Action taken: {result.action_taken}")
            print(f"Confidence: {result.confidence}")
    
    print()
    
    # 6. Rule Engine
    print("6. Rule Engine")
    print("-" * 30)
    
    # Create a rule
    rule = rosix.rule.ROSIX_Rule(
        condition="temperature > 30",
        action="send_alert('High temperature detected')",
        priority=1,
        description="Alert when temperature exceeds 30°C"
    )
    
    print(f"Created rule: {rule.condition} -> {rule.action}")
    print(f"Priority: {rule.priority}")
    print(f"Description: {rule.description}")
    
    # Define rule set
    result = rosix.rule.rosix_rule_define("temperature_rules", [rule])
    print(f"Rule set definition result: {result}")
    
    # List rule sets
    rule_sets = rosix.rule.rosix_rule_list(10)
    print(f"Available rule sets: {rule_sets}")
    
    print()
    
    # 7. Stream Processing
    print("7. Stream Processing")
    print("-" * 30)
    
    # Create a stream processor function
    def process_temperature_data(data, size, context):
        print(f"Processing {size} bytes of temperature data")
    
    # Create stream
    stream = rosix.stream.ROSIX_Stream(
        source=handle,
        process=process_temperature_data,
        context=None,
        buffer_size=1024,
        max_retries=3,
        timeout_ms=5000
    )
    
    print(f"Created stream with ID: {stream.stream_id}")
    print(f"Buffer size: {stream.buffer_size}")
    print(f"Max retries: {stream.max_retries}")
    
    # Open stream
    result = rosix.stream.rosix_stream_open(handle, stream)
    print(f"Stream open result: {result}")
    
    # Start stream
    result = rosix.stream.rosix_stream_start(stream)
    print(f"Stream start result: {result}")
    
    # Check if stream is active
    is_active = rosix.stream.rosix_stream_is_active(stream)
    print(f"Stream is active: {is_active}")
    
    # Stop stream
    result = rosix.stream.rosix_stream_stop(stream)
    print(f"Stream stop result: {result}")
    
    # Close stream
    result = rosix.stream.rosix_stream_close(stream)
    print(f"Stream close result: {result}")
    
    print()
    
    # 8. Workflow Orchestration
    print("8. Workflow Orchestration")
    print("-" * 30)
    
    # Create a workflow
    result = rosix.workflow.rosix_workflow_create("temperature_monitoring")
    print(f"Workflow creation result: {result}")
    
    # Create a task
    task = rosix.workflow.ROSIX_Task(
        task_name="read_temperature",
        dependencies=[],
        timeout_seconds=30,
        retry_count=3,
        description="Read temperature from sensor"
    )
    
    print(f"Created task: {task.task_name}")
    print(f"Timeout: {task.timeout_seconds}s")
    print(f"Retry count: {task.retry_count}")
    
    # Add task to workflow
    result = rosix.workflow.rosix_workflow_add_task("temperature_monitoring", task)
    print(f"Task addition result: {result}")
    
    # List workflows
    workflows = rosix.workflow.rosix_workflow_list(10)
    print(f"Available workflows: {workflows}")
    
    print()
    print("=== Example completed successfully! ===")


if __name__ == "__main__":
    main()
