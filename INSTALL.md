# Installation Instructions for DevOps PR MCP Server

## Quick Start

### Option 1: Install from wheel file (Recommended for testing)

1. Navigate to the dist/ directory
2. Install using pip:
```bash
pip install devops_pr_mcp_server-0.1.0-py3-none-any.whl
```

### Option 2: Install from source distribution

```bash
pip install devops_pr_mcp_server-0.1.0.tar.gz
```

### Option 3: Install in development mode

```bash
pip install -e .
```

## Environment Setup

After installation, you need to set up environment variables:

```bash
# Set environment variables
export AZURE_DEVOPS_PAT="your_personal_access_token"
export AZURE_DEVOPS_ORG="your_organization_name"
```

Or create a `.env` file:
```
AZURE_DEVOPS_PAT=your_personal_access_token
AZURE_DEVOPS_ORG=your_organization_name
```

## Running the Server

After installation, you can run the server using:

```bash
devops-pr-mcp-server
```

## Publishing to PyPI

To publish this package to PyPI:

1. Create accounts on [PyPI](https://pypi.org/) and [Test PyPI](https://test.pypi.org/)

2. Install twine:
```bash
pip install twine
```

3. Upload to Test PyPI first:
```bash
twine upload --repository-url https://test.pypi.org/legacy/ dist/*
```

4. Test installation from Test PyPI:
```bash
pip install --index-url https://test.pypi.org/simple/ devops-pr-mcp-server
```

5. If everything works, upload to PyPI:
```bash
twine upload dist/*
```

## Distribution Files

The build process creates:
- `devops_pr_mcp_server-0.1.0-py3-none-any.whl` - Wheel distribution (preferred)
- `devops_pr_mcp_server-0.1.0.tar.gz` - Source distribution

Both files can be installed with pip and distributed to users.
