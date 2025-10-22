#!/usr/bin/env python3
"""
Confluence Sync Script

Converts markdown documentation to Confluence storage format and syncs to Confluence spaces.

Usage:
    python convert_to_confluence.py                         # Sync all documents
    python convert_to_confluence.py --dry-run               # Show what would be synced
    python convert_to_confluence.py --files path/to/doc.md  # Sync specific files
    python convert_to_confluence.py --space SD              # Sync specific space
    python convert_to_confluence.py --force                 # Force update all pages
"""

import sys
import logging
from pathlib import Path
from typing import List, Optional, Dict, Set
import click
from collections import defaultdict

# Add parent directory to path to import utils
sys.path.insert(0, str(Path(__file__).parent))

from utils.config_loader import load_config, get_project_root, ConfigError
from utils.markdown_parser import parse_document, ParseError
from utils.confluence_api import ConfluenceClient, ConfluenceAPIError
from utils.markdown_converter import MarkdownConverter

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SyncError(Exception):
    """Synchronization error."""
    pass


class ConfluenceSyncer:
    """
    Synchronizes markdown documentation to Confluence.
    """

    def __init__(
        self,
        confluence_client: ConfluenceClient,
        converter: MarkdownConverter,
        config,
        dry_run: bool = False
    ):
        """
        Initialize syncer.

        Args:
            confluence_client: Confluence API client
            converter: Markdown to Confluence converter
            config: Configuration object
            dry_run: If True, show what would be synced without making changes
        """
        self.client = confluence_client
        self.converter = converter
        self.config = config
        self.dry_run = dry_run

        self.page_map = {}  # Maps file paths to Confluence page IDs
        self.stats = {
            'created': 0,
            'updated': 0,
            'skipped': 0,
            'errors': 0
        }

    def sync_documents(
        self,
        file_paths: List[Path],
        force: bool = False
    ) -> Dict:
        """
        Sync multiple documents to Confluence.

        Args:
            file_paths: List of markdown file paths to sync
            force: Force update even if content hasn't changed

        Returns:
            Statistics dictionary
        """
        logger.info(f"{'[DRY RUN] ' if self.dry_run else ''}Syncing {len(file_paths)} documents...")

        # Group documents by space
        docs_by_space = defaultdict(list)

        for file_path in file_paths:
            try:
                doc = parse_document(file_path)

                # Get Confluence metadata
                conf_meta = doc.metadata.get('confluence', {})
                if not conf_meta:
                    logger.warning(f"Skipping {file_path}: No Confluence metadata")
                    self.stats['skipped'] += 1
                    continue

                space_key = conf_meta.get('space')
                if not space_key:
                    logger.warning(f"Skipping {file_path}: No space key defined")
                    self.stats['skipped'] += 1
                    continue

                docs_by_space[space_key].append((file_path, doc))

            except ParseError as e:
                logger.error(f"Error parsing {file_path}: {e}")
                self.stats['errors'] += 1

        # Process each space
        for space_key, docs in docs_by_space.items():
            logger.info(f"\nProcessing space: {space_key}")

            try:
                # Verify space exists
                if not self.dry_run:
                    self.client.get_space(space_key)

                # Sync documents in this space
                for file_path, doc in docs:
                    try:
                        self._sync_document(doc, force)
                    except Exception as e:
                        logger.error(f"Error syncing {file_path}: {e}")
                        self.stats['errors'] += 1

            except ConfluenceAPIError as e:
                logger.error(f"Error accessing space {space_key}: {e}")
                self.stats['errors'] += len(docs)

        # Update converter's page map for cross-reference resolution
        self.converter.set_page_map(self.page_map)

        return self.stats

    def _sync_document(self, doc, force: bool = False) -> None:
        """
        Sync a single document to Confluence.

        Args:
            doc: Document object
            force: Force update even if unchanged
        """
        title = doc.metadata.get('title', 'Untitled')
        conf_meta = doc.metadata.get('confluence', {})

        space_key = conf_meta.get('space')
        parent_title = conf_meta.get('parent')
        labels = conf_meta.get('labels', [])

        logger.info(f"  Syncing: {title}")

        if self.dry_run:
            logger.info(f"    [DRY RUN] Would sync to space {space_key}, parent: {parent_title}")
            return

        # Convert markdown to Confluence format
        confluence_content = self.converter.convert(doc.content, doc.metadata)

        # Check if page exists
        existing_page = self.client.get_page_by_title(space_key, title)

        # Get parent page ID if specified
        parent_id = None
        if parent_title:
            parent_page = self.client.get_page_by_title(space_key, parent_title)
            if parent_page:
                parent_id = parent_page['id']
            else:
                logger.warning(f"    Parent page '{parent_title}' not found")

        if existing_page:
            # Update existing page
            page_id = existing_page['id']

            # Check if content has changed (unless force)
            if not force:
                current_content = existing_page.get('body', {}).get('storage', {}).get('value', '')
                if current_content == confluence_content:
                    logger.info(f"    Skipped: No changes")
                    self.stats['skipped'] += 1
                    self.page_map[str(doc.file_path)] = page_id
                    return

            # Update the page
            version = existing_page.get('version', {}).get('number', 1)
            self.client.update_page(
                page_id=page_id,
                title=title,
                body=confluence_content,
                version=version,
                labels=labels
            )

            logger.info(f"    Updated: {self.client.get_page_url(page_id)}")
            self.stats['updated'] += 1
            self.page_map[str(doc.file_path)] = page_id

        else:
            # Create new page
            page = self.client.create_page(
                space_key=space_key,
                title=title,
                body=confluence_content,
                parent_id=parent_id,
                labels=labels
            )

            page_id = page['id']
            logger.info(f"    Created: {self.client.get_page_url(page_id)}")
            self.stats['created'] += 1
            self.page_map[str(doc.file_path)] = page_id

    def print_summary(self) -> None:
        """Print sync summary statistics."""
        print("\n" + "=" * 80)
        print("SYNC SUMMARY")
        print("=" * 80)
        print(f"Pages created:  {self.stats['created']}")
        print(f"Pages updated:  {self.stats['updated']}")
        print(f"Pages skipped:  {self.stats['skipped']}")
        print(f"Errors:         {self.stats['errors']}")
        print("=" * 80)


def find_markdown_files(
    root_dir: Path,
    subdirectory: Optional[str] = None,
    space_key: Optional[str] = None
) -> List[Path]:
    """
    Find all markdown files to sync.

    Args:
        root_dir: Project root directory
        subdirectory: Specific subdirectory to scan
        space_key: Filter by Confluence space key

    Returns:
        List of markdown file paths
    """
    search_dirs = []

    if subdirectory:
        search_dir = root_dir / subdirectory
        if search_dir.exists():
            search_dirs.append(search_dir)
    else:
        # Default: scan requirements and specifications
        for dir_name in ['requirements', 'specifications']:
            dir_path = root_dir / dir_name
            if dir_path.exists():
                search_dirs.append(dir_path)

    files = []
    for search_dir in search_dirs:
        for md_file in search_dir.rglob('*.md'):
            # Skip special files
            if md_file.name.startswith('_') or md_file.name == 'README.md':
                continue

            # Filter by space if specified
            if space_key:
                try:
                    doc = parse_document(md_file)
                    conf_space = doc.metadata.get('confluence', {}).get('space')
                    if conf_space != space_key:
                        continue
                except:
                    continue

            files.append(md_file)

    return sorted(files)


@click.command()
@click.option(
    '--dry-run',
    is_flag=True,
    help='Show what would be synced without making changes'
)
@click.option(
    '--files',
    multiple=True,
    type=click.Path(exists=True),
    help='Specific files to sync'
)
@click.option(
    '--space',
    help='Sync only documents for specified Confluence space'
)
@click.option(
    '--force',
    is_flag=True,
    help='Force update even if content unchanged'
)
@click.option(
    '--verbose',
    is_flag=True,
    help='Show detailed output'
)
def main(dry_run, files, space, force, verbose):
    """Sync markdown documentation to Confluence."""
    try:
        # Configure logging
        if verbose:
            logging.getLogger().setLevel(logging.DEBUG)

        logger.info("Starting Confluence sync...")

        # Load configuration
        config = load_config()
        project_root = get_project_root()

        logger.info(f"Project root: {project_root}")

        # Initialize Confluence client
        confluence_config = config.confluence
        client = ConfluenceClient(
            base_url=confluence_config.get('url'),
            cloud_id=confluence_config.get('cloud_id'),
            timeout=confluence_config.get('timeout', 30),
            max_retries=confluence_config.get('max_retries', 3),
            retry_delay=confluence_config.get('retry_delay', 2)
        )

        # Initialize converter
        converter = MarkdownConverter()

        # Initialize syncer
        syncer = ConfluenceSyncer(
            confluence_client=client,
            converter=converter,
            config=config,
            dry_run=dry_run
        )

        # Find files to sync
        if files:
            file_paths = [Path(f).resolve() for f in files]
        else:
            file_paths = find_markdown_files(
                root_dir=project_root,
                space_key=space
            )

        if not file_paths:
            logger.warning("No files found to sync")
            return 0

        logger.info(f"Found {len(file_paths)} files to sync")

        # Sync documents
        stats = syncer.sync_documents(file_paths, force=force)

        # Print summary
        syncer.print_summary()

        # Exit with error if any errors occurred
        if stats['errors'] > 0:
            logger.error("Sync completed with errors")
            return 1

        logger.info("Sync completed successfully!")
        return 0

    except ConfigError as e:
        logger.error(f"Configuration error: {e}")
        return 1
    except ConfluenceAPIError as e:
        logger.error(f"Confluence API error: {e}")
        return 1
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
