"""
GDPval Base Package

A Python package for Docker Images and analysis to partially replicate
OpenAI's GDPval.
"""

__version__ = "0.1.0"
__author__ = "Closedloop Technologies"
__email__ = "info@closedloop.tech"

from .core import GDPvalAnalyzer

__all__ = ["GDPvalAnalyzer"]
