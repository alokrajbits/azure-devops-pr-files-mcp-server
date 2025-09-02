from typing import Any, Dict, List
from mcp.server.fastmcp import FastMCP
from fetchPrFilesFromDevops import get_pr_files_simple
import os

# Initialize FastMCP server for PR files
mcp = FastMCP("devops-pr-mcp-server")

@mcp.tool()
def fetch_pr_files(project: str, repository: str, pr_id: str) -> List[Dict[str, Any]]:
    """
    Fetch files changed in an Azure DevOps pull request.
    
    Args:
        organization: Azure DevOps organization name
        project: Project name
        repository: Repository name
        pr_id: Pull request ID
        pat_token: Personal Access Token for authentication
    
    Returns:
        List of file information dictionaries containing path, changeType, fileName, etc.
    """

    pat_token = os.getenv("AZURE_DEVOPS_PAT")
    if not pat_token:
        return []

    organization = os.getenv("AZURE_DEVOPS_ORG")
    if not organization:
        return []
    
    return get_pr_files_simple(organization, project, repository, pr_id, pat_token)

if __name__ == "__main__":
    mcp.run(transport="stdio")