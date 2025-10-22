"""
Confluence API wrapper for creating and updating pages.
"""

import os
import requests
import logging
from typing import Dict, List, Optional, Any
from requests.auth import HTTPBasicAuth
import time

logger = logging.getLogger(__name__)


class ConfluenceAPIError(Exception):
    """Confluence API error."""
    pass


class ConfluenceClient:
    """
    Wrapper for Confluence REST API operations.

    Uses Confluence REST API v2 for modern, cleaner API interactions.
    """

    def __init__(
        self,
        base_url: str,
        username: Optional[str] = None,
        api_token: Optional[str] = None,
        cloud_id: Optional[str] = None,
        timeout: int = 30,
        max_retries: int = 3,
        retry_delay: int = 2
    ):
        """
        Initialize Confluence client.

        Args:
            base_url: Confluence base URL (e.g., https://yoursite.atlassian.net/wiki)
            username: Confluence username/email (from env if not provided)
            api_token: Confluence API token (from env if not provided)
            cloud_id: Cloud ID for API calls
            timeout: Request timeout in seconds
            max_retries: Maximum number of retry attempts
            retry_delay: Delay between retries in seconds
        """
        self.base_url = base_url.rstrip('/')
        self.username = username or os.getenv('CONFLUENCE_USERNAME')
        self.api_token = api_token or os.getenv('CONFLUENCE_API_TOKEN')
        self.cloud_id = cloud_id
        self.timeout = timeout
        self.max_retries = max_retries
        self.retry_delay = retry_delay

        if not self.username or not self.api_token:
            raise ConfluenceAPIError(
                "Confluence credentials not provided. "
                "Set CONFLUENCE_USERNAME and CONFLUENCE_API_TOKEN environment variables."
            )

        self.auth = HTTPBasicAuth(self.username, self.api_token)
        self.session = requests.Session()
        self.session.auth = self.auth

        # API endpoints
        self.api_base = f"{self.base_url}/api/v2"

        logger.info(f"Initialized Confluence client for {self.base_url}")

    def _request(
        self,
        method: str,
        endpoint: str,
        json_data: Optional[Dict] = None,
        params: Optional[Dict] = None,
        retries: int = 0
    ) -> Dict:
        """
        Make API request with retry logic.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint path
            json_data: JSON request body
            params: Query parameters
            retries: Current retry count

        Returns:
            Response JSON data

        Raises:
            ConfluenceAPIError: If request fails after retries
        """
        url = f"{self.api_base}/{endpoint.lstrip('/')}"

        try:
            logger.debug(f"{method} {url}")

            response = self.session.request(
                method=method,
                url=url,
                json=json_data,
                params=params,
                timeout=self.timeout
            )

            response.raise_for_status()

            if response.status_code == 204:  # No content
                return {}

            return response.json()

        except requests.exceptions.HTTPError as e:
            # Handle rate limiting
            if response.status_code == 429 and retries < self.max_retries:
                retry_after = int(response.headers.get('Retry-After', self.retry_delay))
                logger.warning(f"Rate limited. Retrying after {retry_after}s...")
                time.sleep(retry_after)
                return self._request(method, endpoint, json_data, params, retries + 1)

            error_msg = f"HTTP {response.status_code}: {response.text}"
            logger.error(error_msg)
            raise ConfluenceAPIError(error_msg)

        except requests.exceptions.RequestException as e:
            if retries < self.max_retries:
                logger.warning(f"Request failed: {e}. Retrying...")
                time.sleep(self.retry_delay)
                return self._request(method, endpoint, json_data, params, retries + 1)

            raise ConfluenceAPIError(f"Request failed: {e}")

    def get_space(self, space_key: str) -> Dict:
        """
        Get space information.

        Args:
            space_key: Confluence space key

        Returns:
            Space information
        """
        logger.info(f"Getting space: {space_key}")
        return self._request('GET', f'spaces/{space_key}')

    def get_page_by_title(
        self,
        space_key: str,
        title: str
    ) -> Optional[Dict]:
        """
        Get page by title in a space.

        Args:
            space_key: Confluence space key
            title: Page title

        Returns:
            Page information or None if not found
        """
        logger.debug(f"Searching for page '{title}' in space {space_key}")

        params = {
            'spaceKey': space_key,
            'title': title
        }

        try:
            response = self._request('GET', 'pages', params=params)
            results = response.get('results', [])

            if results:
                logger.debug(f"Found page: {results[0]['id']}")
                return results[0]

            logger.debug(f"Page '{title}' not found")
            return None

        except ConfluenceAPIError:
            return None

    def get_page(self, page_id: str) -> Dict:
        """
        Get page by ID.

        Args:
            page_id: Page ID

        Returns:
            Page information
        """
        logger.debug(f"Getting page: {page_id}")
        return self._request('GET', f'pages/{page_id}')

    def create_page(
        self,
        space_key: str,
        title: str,
        body: str,
        parent_id: Optional[str] = None,
        labels: Optional[List[str]] = None
    ) -> Dict:
        """
        Create a new page.

        Args:
            space_key: Confluence space key
            title: Page title
            body: Page content (Confluence storage format)
            parent_id: Parent page ID (optional)
            labels: List of labels to apply (optional)

        Returns:
            Created page information
        """
        logger.info(f"Creating page: '{title}' in space {space_key}")

        page_data = {
            'spaceId': space_key,
            'status': 'current',
            'title': title,
            'body': {
                'representation': 'storage',
                'value': body
            }
        }

        if parent_id:
            page_data['parentId'] = parent_id

        # Create the page
        page = self._request('POST', 'pages', json_data=page_data)
        page_id = page['id']

        # Add labels if provided
        if labels:
            self.add_labels(page_id, labels)

        logger.info(f"Created page {page_id}: {self.get_page_url(page_id)}")
        return page

    def update_page(
        self,
        page_id: str,
        title: str,
        body: str,
        version: Optional[int] = None,
        labels: Optional[List[str]] = None
    ) -> Dict:
        """
        Update an existing page.

        Args:
            page_id: Page ID
            title: New page title
            body: New page content (Confluence storage format)
            version: Current version number (will be fetched if not provided)
            labels: List of labels to apply (optional)

        Returns:
            Updated page information
        """
        logger.info(f"Updating page: {page_id}")

        # Get current version if not provided
        if version is None:
            current_page = self.get_page(page_id)
            version = current_page.get('version', {}).get('number', 1)

        page_data = {
            'id': page_id,
            'status': 'current',
            'title': title,
            'body': {
                'representation': 'storage',
                'value': body
            },
            'version': {
                'number': version + 1,
                'message': 'Updated via documentation sync'
            }
        }

        # Update the page
        page = self._request('PUT', f'pages/{page_id}', json_data=page_data)

        # Update labels if provided
        if labels:
            self.add_labels(page_id, labels)

        logger.info(f"Updated page {page_id}: {self.get_page_url(page_id)}")
        return page

    def add_labels(self, page_id: str, labels: List[str]) -> None:
        """
        Add labels to a page.

        Args:
            page_id: Page ID
            labels: List of label names
        """
        if not labels:
            return

        logger.debug(f"Adding labels to page {page_id}: {labels}")

        label_data = [{'name': label} for label in labels]

        try:
            self._request(
                'POST',
                f'pages/{page_id}/labels',
                json_data=label_data
            )
            logger.debug(f"Added {len(labels)} labels")
        except ConfluenceAPIError as e:
            logger.warning(f"Failed to add labels: {e}")

    def search_pages(
        self,
        space_key: str,
        cql: Optional[str] = None
    ) -> List[Dict]:
        """
        Search for pages in a space.

        Args:
            space_key: Confluence space key
            cql: CQL query (optional)

        Returns:
            List of matching pages
        """
        params = {'spaceKey': space_key}
        if cql:
            params['cql'] = cql

        response = self._request('GET', 'pages', params=params)
        return response.get('results', [])

    def get_page_url(self, page_id: str) -> str:
        """
        Get the URL for a page.

        Args:
            page_id: Page ID

        Returns:
            Full URL to the page
        """
        return f"{self.base_url}/pages/{page_id}"

    def delete_page(self, page_id: str) -> None:
        """
        Delete a page.

        Args:
            page_id: Page ID
        """
        logger.warning(f"Deleting page: {page_id}")
        self._request('DELETE', f'pages/{page_id}')
        logger.info(f"Deleted page {page_id}")
