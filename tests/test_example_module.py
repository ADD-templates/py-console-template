# tests/test_example_module.py
"""
Tests para el módulo de ejemplo.
"""

import pytest
from src.modules.example_module import ExampleClass


class TestExampleClass:
    """Suite de tests para ExampleClass."""
    
    def setup_method(self):
        """Configuración antes de cada test."""
        self.example = ExampleClass()
    
    def test_initialization(self):
        """Test de inicialización de la clase."""
        assert self.example is not None
    
    def test_run_method(self):
        """Test del método run."""
        result = self.example.run()
        assert result is True
    
    def test_process_data(self):
        """Test del método process_data."""
        test_data = "test"
        result = self.example.process_data(test_data)
        assert result == test_data