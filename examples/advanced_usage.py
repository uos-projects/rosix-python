#!/usr/bin/env python3
"""
ROSIX Python Advanced Usage Example

This example demonstrates advanced usage of the ROSIX Python interface
including AI agents, rule engines, stream processing, and workflow orchestration.
"""

import rosix
from rosix.ai import ROSIX_Agent, ROSIX_AgentContext
from rosix.rule import ROSIX_Rule, ROSIX_RuleContext
from rosix.stream import ROSIX_Stream
from rosix.workflow import ROSIX_Task, ROSIX_WorkflowContext


def main():
    """Main function demonstrating advanced ROSIX usage."""
    print("=== ROSIX Python Advanced Usage Example ===\n")

    # 1. AI Agent with Planning
    print("1. AI Agent with Planning")
    print("-" * 30)

    # Create a specialized AI agent
    agent = ROSIX_Agent(
        model_uri="gpt-4",
        prompt=(
            "You are an intelligent building management system that monitors "
            "and controls environmental conditions."
        ),
        capabilities=(
            '["temperature_control", "energy_optimization", "predictive_analysis"]'
        ),
        version="2.0",
        max_tokens=2000,
        temperature=0.3,
    )

    # Create agent
    result = rosix.ai.rosix_agent_create(agent)
    print(f"AI agent creation result: {result}")

    # Get agent ID
    agents = rosix.ai.rosix_agent_list(10)
    if agents:
        agent_id = agents[0]
        print(f"Created agent with ID: {agent_id}")

        # Create execution context for complex intent
        context = ROSIX_AgentContext(
            session_id="building_management_session",
            user_id="building_manager",
            intent="Optimize energy consumption while maintaining comfort levels",
            context="Building has 50 rooms, current energy usage is 1500 kWh/day",
        )

        # Invoke agent
        result = rosix.ai.rosix_agent_invoke(agent_id, context)
        if result:
            print(f"Agent response: {result.response}")
            print(f"Action taken: {result.action_taken}")
            print(f"Confidence: {result.confidence}")
            print(f"Reasoning: {result.reasoning}")

        # Create a plan
        plan = rosix.ai.rosix_agent_create_plan(
            agent_id, "Implement energy-saving measures"
        )
        if plan:
            print(f"Created plan: {plan.description}")
            print(f"Plan ID: {plan.plan_id}")
            print(f"Priority: {plan.priority}")

            # Execute the plan
            plan_result = rosix.ai.rosix_agent_execute_plan(plan.plan_id)
            if plan_result:
                print(f"Plan execution result: {plan_result.response}")

    print()

    # 2. Complex Rule Engine
    print("2. Complex Rule Engine")
    print("-" * 30)

    # Create multiple rules for building management
    rules = [
        ROSIX_Rule(
            condition="temperature > 28",
            action="turn_on_cooling_system()",
            priority=3,
            description="High temperature alert",
        ),
        ROSIX_Rule(
            condition="temperature < 18",
            action="turn_on_heating_system()",
            priority=3,
            description="Low temperature alert",
        ),
        ROSIX_Rule(
            condition="energy_usage > 2000",
            action="reduce_lighting_intensity()",
            priority=2,
            description="Energy conservation",
        ),
        ROSIX_Rule(
            condition="occupancy == 0",
            action="set_eco_mode()",
            priority=1,
            description="Eco mode when unoccupied",
        ),
    ]

    # Define rule set
    result = rosix.rule.rosix_rule_define("building_management_rules", rules)
    print(f"Rule set definition result: {result}")

    # Enable rule set
    result = rosix.rule.rosix_rule_enable("building_management_rules")
    print(f"Rule set enable result: {result}")

    # Test rule execution
    rule_context = ROSIX_RuleContext(
        source=1,  # Mock resource handle
        event_type="temperature_update",
        event_data={"temperature": 30, "room": "conference_room"},
    )

    rule_result = rosix.rule.rosix_rule_execute(rule_context)
    if rule_result:
        print(f"Rule execution result: {rule_result.message}")
        print(f"Action taken: {rule_result.action_taken}")
        print(f"Success: {rule_result.success}")

    # Get rule statistics
    stats = rosix.rule.rosix_rule_get_stats("building_management_rules")
    if stats:
        print(f"Rule statistics: {stats}")

    print()

    # 3. Advanced Stream Processing
    print("3. Advanced Stream Processing")
    print("-" * 30)

    # Create multiple stream processors
    def temperature_processor(data, size, context):
        print(f"Temperature processor: {size} bytes")
        # In real implementation, this would process temperature data

    def humidity_processor(data, size, context):
        print(f"Humidity processor: {size} bytes")
        # In real implementation, this would process humidity data

    def energy_processor(data, size, context):
        print(f"Energy processor: {size} bytes")
        # In real implementation, this would process energy data

    # Create streams for different sensors
    temperature_stream = ROSIX_Stream(
        source=1,  # Mock temperature sensor
        process=temperature_processor,
        context={"sensor_type": "temperature"},
        buffer_size=2048,
        max_retries=5,
        timeout_ms=10000,
    )

    humidity_stream = ROSIX_Stream(
        source=2,  # Mock humidity sensor
        process=humidity_processor,
        context={"sensor_type": "humidity"},
        buffer_size=1024,
        max_retries=3,
        timeout_ms=5000,
    )

    energy_stream = ROSIX_Stream(
        source=3,  # Mock energy meter
        process=energy_processor,
        context={"sensor_type": "energy"},
        buffer_size=4096,
        max_retries=2,
        timeout_ms=15000,
    )

    print("Created multiple streams:")
    print(f"Temperature stream ID: {temperature_stream.stream_id}")
    print(f"Humidity stream ID: {humidity_stream.stream_id}")
    print(f"Energy stream ID: {energy_stream.stream_id}")

    # Open and start streams
    streams = [temperature_stream, humidity_stream, energy_stream]
    for stream in streams:
        result = rosix.stream.rosix_stream_open(stream.source, stream)
        print(f"Stream {stream.stream_id} open result: {result}")

        result = rosix.stream.rosix_stream_start(stream)
        print(f"Stream {stream.stream_id} start result: {result}")

    # Add filters and transformations
    def data_filter(data, size, context):
        # Filter out invalid data
        return size > 0

    def data_transform(data, size, context):
        # Transform data format
        print(f"Transforming {size} bytes of data")

    for stream in streams:
        # Add filter
        result = rosix.stream.rosix_stream_add_filter(stream, data_filter, None)
        print(f"Filter added to stream {stream.stream_id}: {result}")

        # Add transformation
        result = rosix.stream.rosix_stream_add_transform(stream, data_transform, None)
        print(f"Transform added to stream {stream.stream_id}: {result}")

        # Set rate limit
        result = rosix.stream.rosix_stream_set_rate_limit(
            stream, 100
        )  # 100 messages/second
        print(f"Rate limit set for stream {stream.stream_id}: {result}")

    # Get stream statistics
    for stream in streams:
        stats = rosix.stream.rosix_stream_get_stats(stream)
        if stats:
            print(
                f"Stream {stream.stream_id} stats: {stats.bytes_processed} bytes, "
                f"{stats.messages_processed} messages"
            )

        buffer_usage = rosix.stream.rosix_stream_get_buffer_usage(stream)
        print(f"Stream {stream.stream_id} buffer usage: {buffer_usage}%")

    # Stop and close streams
    for stream in streams:
        result = rosix.stream.rosix_stream_stop(stream)
        print(f"Stream {stream.stream_id} stop result: {result}")

        result = rosix.stream.rosix_stream_close(stream)
        print(f"Stream {stream.stream_id} close result: {result}")

    print()

    # 4. Complex Workflow Orchestration
    print("4. Complex Workflow Orchestration")
    print("-" * 30)

    # Create a complex workflow for building management
    result = rosix.workflow.rosix_workflow_create("building_management_workflow")
    print(f"Workflow creation result: {result}")

    # Define task executor functions
    def read_sensor_data(context):
        print("Reading sensor data...")
        return rosix.ROSIX_SUCCESS

    def analyze_data(context):
        print("Analyzing sensor data...")
        return rosix.ROSIX_SUCCESS

    def control_systems(context):
        print("Controlling building systems...")
        return rosix.ROSIX_SUCCESS

    def generate_report(context):
        print("Generating management report...")
        return rosix.ROSIX_SUCCESS

    def send_alerts(context):
        print("Sending alerts if needed...")
        return rosix.ROSIX_SUCCESS

    # Create tasks with dependencies
    tasks = [
        ROSIX_Task(
            task_name="read_sensors",
            dependencies=[],
            execute=read_sensor_data,
            context={"sensors": ["temperature", "humidity", "energy"]},
            timeout_seconds=60,
            retry_count=3,
            description="Read data from all building sensors",
        ),
        ROSIX_Task(
            task_name="analyze_data",
            dependencies=["read_sensors"],
            execute=analyze_data,
            context={"analysis_type": "trend_analysis"},
            timeout_seconds=120,
            retry_count=2,
            description="Analyze sensor data for trends and anomalies",
        ),
        ROSIX_Task(
            task_name="control_systems",
            dependencies=["analyze_data"],
            execute=control_systems,
            context={"systems": ["hvac", "lighting", "security"]},
            timeout_seconds=90,
            retry_count=3,
            description="Control building systems based on analysis",
        ),
        ROSIX_Task(
            task_name="generate_report",
            dependencies=["analyze_data"],
            execute=generate_report,
            context={"report_type": "daily_summary"},
            timeout_seconds=30,
            retry_count=1,
            description="Generate daily management report",
        ),
        ROSIX_Task(
            task_name="send_alerts",
            dependencies=["control_systems", "generate_report"],
            execute=send_alerts,
            context={"alert_types": ["email", "sms", "dashboard"]},
            timeout_seconds=45,
            retry_count=2,
            description="Send alerts to management if needed",
        ),
    ]

    # Add tasks to workflow
    for task in tasks:
        result = rosix.workflow.rosix_workflow_add_task(
            "building_management_workflow", task
        )
        print(f"Added task '{task.task_name}' to workflow: {result}")

    # Validate workflow dependencies
    result = rosix.workflow.rosix_workflow_validate_dependencies(
        "building_management_workflow"
    )
    print(f"Workflow dependency validation: {result}")

    # Set workflow schedule
    result = rosix.workflow.rosix_workflow_set_schedule(
        "building_management_workflow",
        "scheduled",
        '{"cron": "0 */6 * * *", "timezone": "UTC"}',
    )
    print(f"Workflow schedule set: {result}")

    # Create execution context
    execution_context = ROSIX_WorkflowContext(
        execution_id="building_mgmt_exec_001",
        workflow_name="building_management_workflow",
        user_data={"building_id": "building_001", "manager": "john_doe"},
    )

    # Start workflow execution
    result = rosix.workflow.rosix_workflow_start(
        "building_management_workflow", execution_context
    )
    print(f"Workflow start result: {result}")

    # Monitor workflow execution
    status = rosix.workflow.rosix_workflow_get_status(execution_context.execution_id)
    if status:
        print(f"Workflow status: {status.status}")
        print(f"Current task: {status.current_task}")
        print(f"Start time: {status.start_time}")

    # Get workflow result
    result = rosix.workflow.rosix_workflow_get_result(execution_context.execution_id)
    if result:
        print(f"Workflow execution result: {result.overall_result}")
        print(f"Total duration: {result.total_duration} seconds")
        print(f"Summary: {result.summary}")
        print(f"Task results: {len(result.task_results)} tasks completed")

    # List running workflows
    running_workflows = rosix.workflow.rosix_workflow_list_running(10)
    print(f"Running workflows: {running_workflows}")

    # Stop workflow
    result = rosix.workflow.rosix_workflow_stop(execution_context.execution_id)
    print(f"Workflow stop result: {result}")

    print()

    # 5. Integration Example
    print("5. Integration Example")
    print("-" * 30)

    # Create a comprehensive building management system
    print("Creating comprehensive building management system...")

    # 1. Create AI agent for intelligent control
    building_agent = ROSIX_Agent(
        model_uri="gpt-4",
        prompt=(
            "You are an intelligent building management system that optimizes "
            "energy usage and comfort."
        ),
        capabilities=(
            '["energy_optimization", "comfort_control", "predictive_maintenance"]'
        ),
        version="3.0",
        max_tokens=3000,
        temperature=0.2,
    )

    agent_result = rosix.ai.rosix_agent_create(building_agent)
    print(f"Building AI agent created: {agent_result}")

    # 2. Create rules for automated control
    automation_rules = [
        ROSIX_Rule(
            condition="time >= 18:00 AND occupancy == 0",
            action="activate_eco_mode()",
            priority=2,
            description="Evening eco mode",
        ),
        ROSIX_Rule(
            condition="temperature > 30 AND energy_usage > 1500",
            action="optimize_cooling()",
            priority=3,
            description="Energy-efficient cooling",
        ),
        ROSIX_Rule(
            condition="weather_forecast == 'hot' AND time >= 14:00",
            action="pre_cool_building()",
            priority=1,
            description="Predictive cooling",
        ),
    ]

    rule_result = rosix.rule.rosix_rule_define("building_automation", automation_rules)
    print(f"Automation rules created: {rule_result}")

    # 3. Create monitoring workflow
    monitoring_workflow = rosix.workflow.rosix_workflow_create("building_monitoring")
    print(f"Monitoring workflow created: {monitoring_workflow}")

    # 4. Create data collection streams
    def collect_building_data(data, size, context):
        print(f"Collecting building data: {size} bytes")

    monitoring_stream = ROSIX_Stream(
        source=1,
        process=collect_building_data,
        context={"building_id": "building_001"},
        buffer_size=8192,
        max_retries=5,
        timeout_ms=20000,
    )

    stream_result = rosix.stream.rosix_stream_open(1, monitoring_stream)
    print(f"Monitoring stream created: {stream_result}")

    # 5. Demonstrate system integration
    print("\nDemonstrating integrated system operation...")

    # Simulate system operation
    print("1. AI agent analyzing building conditions...")
    agents = rosix.ai.rosix_agent_list(10)
    if agents:
        agent_id = agents[0]
        context = ROSIX_AgentContext(
            session_id="building_analysis",
            user_id="system",
            intent="Analyze current building conditions and optimize energy usage",
        )
        ai_result = rosix.ai.rosix_agent_invoke(agent_id, context)
        if ai_result:
            print(f"   AI Analysis: {ai_result.response}")

    print("2. Rules engine processing sensor data...")
    rule_context = ROSIX_RuleContext(
        source=1,
        event_type="sensor_update",
        event_data={
            "temperature": 32,
            "energy_usage": 1800,
            "occupancy": 0,
            "time": "19:30",
        },
    )
    rule_result = rosix.rule.rosix_rule_execute(rule_context)
    if rule_result:
        print(f"   Rule Action: {rule_result.action_taken}")

    print("3. Stream processing collecting data...")
    stream_result = rosix.stream.rosix_stream_start(monitoring_stream)
    print(
        f"   Stream Status: "
        f"{'Active' if stream_result == rosix.ROSIX_SUCCESS else 'Inactive'}"
    )

    print("4. Workflow orchestrating system operations...")
    workflow_context = ROSIX_WorkflowContext(
        execution_id="building_ops_001",
        workflow_name="building_monitoring"
    )
    workflow_result = rosix.workflow.rosix_workflow_start(
        "building_monitoring", workflow_context
    )
    print(
        f"   Workflow Status: "
        f"{'Running' if workflow_result == rosix.ROSIX_SUCCESS else 'Stopped'}"
    )

    print()
    print("=== Advanced Example completed successfully! ===")


if __name__ == "__main__":
    main()
