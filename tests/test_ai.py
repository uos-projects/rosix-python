"""
Tests for ROSIX AI Interface

This module contains tests for the AI interfaces.
"""

import unittest
import rosix
from rosix.ai import ROSIX_Agent, ROSIX_AgentContext, ROSIX_AgentResult


class TestAIInteface(unittest.TestCase):
    """Test cases for AI interface."""
    
    def test_agent_creation(self):
        """Test AI agent creation."""
        # Create an agent
        agent = ROSIX_Agent(
            model_uri="gpt-3.5-turbo",
            prompt="You are a helpful assistant.",
            capabilities='["text_generation", "question_answering"]',
            version="1.0",
            max_tokens=1000,
            temperature=0.7
        )
        
        self.assertEqual(agent.model_uri, "gpt-3.5-turbo")
        self.assertEqual(agent.prompt, "You are a helpful assistant.")
        self.assertEqual(agent.temperature, 0.7)
    
    def test_agent_management(self):
        """Test AI agent management operations."""
        # Create an agent
        agent = ROSIX_Agent(
            model_uri="gpt-3.5-turbo",
            prompt="You are a helpful assistant."
        )
        
        # Test agent creation
        result = rosix.ai.rosix_agent_create(agent)
        self.assertEqual(result, rosix.ROSIX_SUCCESS)
        
        # Test agent listing
        agents = rosix.ai.rosix_agent_list(10)
        self.assertIsInstance(agents, list)
        
        # Test agent deletion
        if agents:
            result = rosix.ai.rosix_agent_delete(agents[0])
            self.assertEqual(result, rosix.ROSIX_SUCCESS)
    
    def test_agent_execution(self):
        """Test AI agent execution."""
        # Create an agent
        agent = ROSIX_Agent(
            model_uri="gpt-3.5-turbo",
            prompt="You are a helpful assistant."
        )
        
        # Create agent
        result = rosix.ai.rosix_agent_create(agent)
        self.assertEqual(result, rosix.ROSIX_SUCCESS)
        
        # Get agent ID
        agents = rosix.ai.rosix_agent_list(10)
        if agents:
            agent_id = agents[0]
            
            # Create execution context
            context = ROSIX_AgentContext(
                session_id="test_session",
                user_id="test_user",
                intent="What is the weather like?"
            )
            
            # Test agent invocation
            result = rosix.ai.rosix_agent_invoke(agent_id, context)
            self.assertIsInstance(result, ROSIX_AgentResult)
            self.assertEqual(result.result_code, rosix.ROSIX_SUCCESS)
    
    def test_agent_planning(self):
        """Test AI agent planning."""
        # Create an agent
        agent = ROSIX_Agent(
            model_uri="gpt-3.5-turbo",
            prompt="You are a helpful assistant."
        )
        
        # Create agent
        result = rosix.ai.rosix_agent_create(agent)
        self.assertEqual(result, rosix.ROSIX_SUCCESS)
        
        # Get agent ID
        agents = rosix.ai.rosix_agent_list(10)
        if agents:
            agent_id = agents[0]
            
            # Test plan creation
            plan = rosix.ai.rosix_agent_create_plan(agent_id, "Plan a trip to Paris")
            self.assertIsNotNone(plan)
            self.assertEqual(plan.description, "Plan for intent: Plan a trip to Paris")
            
            # Test plan execution
            result = rosix.ai.rosix_agent_execute_plan(plan.plan_id)
            self.assertIsInstance(result, ROSIX_AgentResult)
            self.assertEqual(result.result_code, rosix.ROSIX_SUCCESS)
    
    def test_agent_communication(self):
        """Test AI agent communication."""
        # Create two agents
        agent1 = ROSIX_Agent(
            model_uri="gpt-3.5-turbo",
            prompt="You are agent 1."
        )
        agent2 = ROSIX_Agent(
            model_uri="gpt-3.5-turbo",
            prompt="You are agent 2."
        )
        
        # Create agents
        result1 = rosix.ai.rosix_agent_create(agent1)
        result2 = rosix.ai.rosix_agent_create(agent2)
        self.assertEqual(result1, rosix.ROSIX_SUCCESS)
        self.assertEqual(result2, rosix.ROSIX_SUCCESS)
        
        # Get agent IDs
        agents = rosix.ai.rosix_agent_list(10)
        if len(agents) >= 2:
            agent_id1 = agents[0]
            agent_id2 = agents[1]
            
            # Test message sending
            result = rosix.ai.rosix_agent_send_message(
                agent_id1, agent_id2, "Hello from agent 1"
            )
            self.assertEqual(result, rosix.ROSIX_SUCCESS)
            
            # Test message retrieval
            messages = rosix.ai.rosix_agent_get_messages(agent_id2, 10)
            self.assertIsInstance(messages, list)


if __name__ == '__main__':
    unittest.main()
