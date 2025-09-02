# DevOps PR MCP Server

A [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server for fetching file changes from Azure DevOps pull requests. This server provides AI assistants with the ability to retrieve and analyze files modified in Azure DevOps pull requests.

## Features

- Fetch file changes from Azure DevOps pull requests
- Support for various change types (add, edit, delete, etc.)
- Secure authentication using Personal Access Tokens (PAT)
- Easy integration with MCP-compatible AI clients

## Installation

### From PyPI (when published)

```bash
pip install devops-pr-mcp-server
```

### From Source

1. Clone the repository:
```bash
git clone https://github.com/yourusername/devops-pr-mcp-server.git
cd devops-pr-mcp-server
```

2. Install the package:
```bash
pip install -e .
```

## Configuration

The server requires two environment variables to be set:

- `AZURE_DEVOPS_PAT`: Your Azure DevOps Personal Access Token
- `AZURE_DEVOPS_ORG`: Your Azure DevOps organization name

### Setting up Environment Variables

1. Create a `.env` file in your project directory:
```env
AZURE_DEVOPS_PAT=your_personal_access_token_here
AZURE_DEVOPS_ORG=your_organization_name
```

2. Or set them as system environment variables:

**Windows (PowerShell):**
```powershell
$env:AZURE_DEVOPS_PAT="your_personal_access_token_here"
$env:AZURE_DEVOPS_ORG="your_organization_name"
```

**Linux/macOS:**
```bash
export AZURE_DEVOPS_PAT="your_personal_access_token_here"
export AZURE_DEVOPS_ORG="your_organization_name"
```

### Creating an Azure DevOps Personal Access Token

1. Go to Azure DevOps and sign in to your organization
2. Click on your profile picture and select "Personal access tokens"
3. Click "New Token"
4. Give your token a name and set the expiration
5. Under "Scopes", select "Code (read)" to access repository data
6. Click "Create" and copy the token

## Usage

### Running the Server

You can run the server directly:

```bash
devops-pr-mcp-server
```

Or using Python:

```bash
python -m devops_pr_mcp_server.main
```

### MCP Client Configuration

To use this server with an MCP client, add it to your client's configuration. For example, with the MCP Inspector:

```json
{
  "mcpServers": {
    "devops-pr": {
      "command": "devops-pr-mcp-server",
      "env": {
        "AZURE_DEVOPS_PAT": "your_pat_token",
        "AZURE_DEVOPS_ORG": "your_organization"
      }
    }
  }
}
```

### Available Tools

#### fetch_pr_files

Fetches files changed in an Azure DevOps pull request.

**Parameters:**
- `project` (string): Project name
- `repository` (string): Repository name  
- `pr_id` (string): Pull request ID

**Returns:**
Array of file objects with the following properties:
- `path`: File path in the repository
- `changeType`: Type of change (add, edit, delete, etc.)
- `fileName`: Name of the file
- `objectId`: Git object ID of the file
- `originalObjectId`: Original Git object ID (for edits)
- `changeTrackingId`: Unique change tracking identifier
- `changeId`: Change identifier

**Example:**
```json
{
  "tool": "fetch_pr_files",
  "arguments": {
    "project": "MyProject",
    "repository": "MyRepository", 
    "pr_id": "123"
  }
}
```

## Development

### Prerequisites

- Python 3.8 or higher
- pip or uv for package management

### Setting up Development Environment

1. Clone the repository:
```bash
git clone https://github.com/yourusername/devops-pr-mcp-server.git
cd devops-pr-mcp-server
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -e .
```

### Running Tests

```bash
python -m pytest tests/
```

### Building the Package

```bash
python -m build
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and add tests
4. Ensure tests pass: `python -m pytest`
5. Commit your changes: `git commit -am 'Add new feature'`
6. Push to the branch: `git push origin feature-name`
7. Create a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Changelog

### 0.1.0
- Initial release
- Basic PR file fetching functionality
- Environment variable configuration
- MCP tool integration

## Security

When using this server:

1. Keep your Personal Access Token secure and never commit it to version control
2. Use environment variables or secure configuration management for credentials
3. Regularly rotate your PAT tokens
4. Grant minimal required permissions to your PAT (Code read access only)

## Troubleshooting

### Common Issues

**"AZURE_DEVOPS_PAT environment variable is required"**
- Make sure you've set the `AZURE_DEVOPS_PAT` environment variable
- Verify the token hasn't expired

**"AZURE_DEVOPS_ORG environment variable is required"**
- Set the `AZURE_DEVOPS_ORG` environment variable with your organization name

**"Request Error: 401 Unauthorized"**
- Check that your PAT token is valid and hasn't expired
- Ensure the token has the necessary permissions (Code read)

**"Request Error: 404 Not Found"**
- Verify the organization, project, repository, and PR ID are correct
- Ensure you have access to the specified resources

## Support

For issues and questions:

1. Check the [troubleshooting section](#troubleshooting)
2. Search existing [GitHub issues](https://github.com/yourusername/devops-pr-mcp-server/issues)
3. Create a new issue with detailed information about your problem