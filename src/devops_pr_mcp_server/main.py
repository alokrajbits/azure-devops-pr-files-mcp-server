#!/usr/bin/env python3
"""Main entry point for the DevOps PR MCP Server."""

import sys
from .server import create_server


def main():
    """Main entry point for the server."""
    try:
        server = create_server()
        server.run(transport="stdio")
    except KeyboardInterrupt:
        print("\nServer stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"Server error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
