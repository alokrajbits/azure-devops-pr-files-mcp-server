"""MCP Server implementation for Azure DevOps PR file fetching."""

from typing import Any, Dict, List
from mcp.server.fastmcp import FastMCP
from .devops_client import get_pr_files_simple
import os


def create_server() -> FastMCP:
    """Create and configure the MCP server."""
    # Initialize FastMCP server for PR files
    mcp = FastMCP("devops-pr-mcp-server")

    @mcp.tool()
    def fetch_pr_files(project: str, repository: str, pr_id: str) -> List[Dict[str, Any]]:
        """
        Fetch files changed in an Azure DevOps pull request.
        
        Args:
            project: Project name
            repository: Repository name
            pr_id: Pull request ID
        
        Returns:
            List of file information dictionaries containing path, changeType, fileName, etc.
        
        Note:
            This tool requires the following environment variables to be set:
            - AZURE_DEVOPS_PAT: Personal Access Token for Azure DevOps authentication
            - AZURE_DEVOPS_ORG: Azure DevOps organization name
        """
        pat_token = os.getenv("AZURE_DEVOPS_PAT")
        if not pat_token:
            raise ValueError("AZURE_DEVOPS_PAT environment variable is required")

        organization = os.getenv("AZURE_DEVOPS_ORG")
        if not organization:
            raise ValueError("AZURE_DEVOPS_ORG environment variable is required")
        
        return get_pr_files_simple(organization, project, repository, pr_id, pat_token)

    return mcp
