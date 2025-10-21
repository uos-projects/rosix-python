"""
Tests for ROSIX Core Interface

This module contains tests for the core ROSIX interfaces.
"""

import unittest
import rosix
from rosix.core import ROSIX_Result, ResourceHandle


class TestCoreInterface(unittest.TestCase):
    """Test cases for core ROSIX interface."""
    
    def test_constants(self):
        """Test that constants are properly defined."""
        self.assertEqual(rosix.ROSIX_SUCCESS, 0)
        self.assertEqual(rosix.ROSIX_ERROR, -1)
        self.assertEqual(rosix.ROSIX_INVALID_HANDLE, -2)
        self.assertEqual(rosix.ROSIX_PERMISSION_DENIED, -3)
        self.assertEqual(rosix.ROSIX_NOT_FOUND, -4)
        self.assertEqual(rosix.ROSIX_ALREADY_EXISTS, -5)
        self.assertEqual(rosix.ROSIX_TIMEOUT, -6)
        self.assertEqual(rosix.ROSIX_INVALID_PARAM, -7)
        self.assertEqual(rosix.ROSIX_OUT_OF_MEMORY, -8)
        self.assertEqual(rosix.ROSIX_NOT_SUPPORTED, -9)
    
    def test_access_modes(self):
        """Test that access modes are properly defined."""
        self.assertEqual(rosix.ROSIX_READ_ONLY, "r")
        self.assertEqual(rosix.ROSIX_WRITE_ONLY, "w")
        self.assertEqual(rosix.ROSIX_READ_WRITE, "rw")
        self.assertEqual(rosix.ROSIX_APPEND, "a")
        self.assertEqual(rosix.ROSIX_CREATE, "c")
        self.assertEqual(rosix.ROSIX_EXCLUSIVE, "x")
    
    def test_event_types(self):
        """Test that event types are properly defined."""
        self.assertEqual(rosix.ROSIX_EVENT_UPDATE, "update")
        self.assertEqual(rosix.ROSIX_EVENT_DELETE, "delete")
        self.assertEqual(rosix.ROSIX_EVENT_ERROR, "error")
        self.assertEqual(rosix.ROSIX_EVENT_STATE_CHANGE, "state_change")
    
    def test_resource_open_close(self):
        """Test resource open and close operations."""
        # Test opening a resource
        handle = rosix.rosix_open("sensor://temperature/room1", "r")
        self.assertIsInstance(handle, int)
        self.assertGreater(handle, 0)
        
        # Test that handle is valid
        self.assertTrue(rosix.is_valid_handle(handle))
        
        # Test closing the resource
        result = rosix.rosix_close(handle)
        self.assertEqual(result, rosix.ROSIX_SUCCESS)
        
        # Test that handle is no longer valid
        self.assertFalse(rosix.is_valid_handle(handle))
    
    def test_resource_read_write(self):
        """Test resource read and write operations."""
        # Open a resource for read/write
        handle = rosix.rosix_open("sensor://temperature/room1", "rw")
        self.assertIsInstance(handle, int)
        
        try:
            # Test writing data
            data = "test data"
            bytes_written = rosix.rosix_write(handle, data)
            self.assertGreater(bytes_written, 0)
            
            # Test reading data
            data_read = rosix.rosix_read(handle, 1024)
            self.assertIsInstance(data_read, bytes)
            
        finally:
            # Clean up
            rosix.rosix_close(handle)
    
    def test_resource_attributes(self):
        """Test resource attribute operations."""
        # Open a resource
        handle = rosix.rosix_open("sensor://temperature/room1", "rw")
        self.assertIsInstance(handle, int)
        
        try:
            # Test setting an attribute
            result = rosix.rosix_setattr(handle, "temperature", "25.5")
            self.assertEqual(result, rosix.ROSIX_SUCCESS)
            
            # Test getting an attribute
            value = rosix.rosix_getattr(handle, "temperature")
            self.assertEqual(value, "25.5")
            
        finally:
            # Clean up
            rosix.rosix_close(handle)
    
    def test_resource_invoke(self):
        """Test resource action invocation."""
        # Open a resource
        handle = rosix.rosix_open("sensor://temperature/room1", "rw")
        self.assertIsInstance(handle, int)
        
        try:
            # Test invoking an action
            result = rosix.rosix_invoke(handle, "get_temperature", '{"unit": "celsius"}')
            self.assertEqual(result, rosix.ROSIX_SUCCESS)
            
        finally:
            # Clean up
            rosix.rosix_close(handle)
    
    def test_error_handling(self):
        """Test error handling."""
        # Test invalid handle
        self.assertFalse(rosix.is_valid_handle(-1))
        
        # Test invalid URI
        with self.assertRaises(Exception):
            rosix.rosix_open("", "r")
        
        # Test invalid mode
        with self.assertRaises(Exception):
            rosix.rosix_open("sensor://temperature/room1", "")


if __name__ == '__main__':
    unittest.main()
