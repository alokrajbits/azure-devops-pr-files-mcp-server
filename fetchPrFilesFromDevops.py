import requests
import base64

def get_pr_files_simple(organization, project, repository, pr_id, pat_token):
    """
    Simple function to get files from Azure DevOps pull request
    """
    # Encode PAT for authentication
    auth_string = base64.b64encode(f':{pat_token}'.encode()).decode()
    
    headers = {
        'Authorization': f'Basic {auth_string}',
        'Content-Type': 'application/json'
    }
    
    # API endpoint for pull request iterations
    base_url = f'https://dev.azure.com/{organization}/{project}/_apis/git/repositories/{repository}'
    iterations_url = f'{base_url}/pullRequests/{pr_id}/iterations?api-version=7.0'
    
    try:
        # Get iterations
        response = requests.get(iterations_url, headers=headers)
        response.raise_for_status()
        
        iterations = response.json()['value']
        if not iterations:
            return []

        # Get latest iteration ID
        latest_iteration_id = iterations[-1]['id']

        # Get file changes for the latest iteration
        changes_url = f'{base_url}/pullRequests/{pr_id}/iterations/{latest_iteration_id}/changes?api-version=7.0'

        response = requests.get(changes_url, headers=headers)
        response.raise_for_status()

        changes_data = response.json()
        
        files = []
        if 'changeEntries' in changes_data:
            for change in changes_data['changeEntries']:
                item = change.get('item', {})
                if not item.get('isFolder', False):  # Only include files, not folders
                    file_info = {
                        'path': item.get('path', ''),
                        'changeType': change.get('changeType', ''),
                        'fileName': item.get('path', '').split('/')[-1],
                        'objectId': item.get('objectId', ''),
                        'originalObjectId': item.get('originalObjectId', ''),
                        'changeTrackingId': change.get('changeTrackingId', ''),
                        'changeId': change.get('changeId', '')
                    }
                    files.append(file_info)

        return files
        
    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e}")
        return []
    except Exception as e:
        print(f"Unexpected Error: {e}")
        return []

