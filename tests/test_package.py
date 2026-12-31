"""
Tests for the package imports and structure.
"""

import gdpval_base
from gdpval_base import GDPvalAnalyzer


def test_package_imports():
    """Test that main package imports work correctly."""
    assert hasattr(gdpval_base, "GDPvalAnalyzer")
    assert hasattr(gdpval_base, "__version__")
    assert gdpval_base.__version__ == "0.1.0"


def test_analyzer_import():
    """Test that the analyzer can be imported directly."""
    analyzer = GDPvalAnalyzer()
    assert analyzer is not None
    assert hasattr(analyzer, "analyze")
    assert hasattr(analyzer, "load_data")
    assert hasattr(analyzer, "get_version")
