"""DevOps PR MCP Server

A Model Context Protocol server for fetching Azure DevOps pull request file changes.
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

from .server import create_server
from .main import main

__all__ = ["create_server", "main"]
