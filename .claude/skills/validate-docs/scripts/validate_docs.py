#!/usr/bin/env python3
"""
Documentation Validation Script

Validates markdown documents with YAML frontmatter against configuration rules.
Checks for:
- Required frontmatter fields
- Valid field values (status, dates, etc.)
- Broken internal links
- Confluence-incompatible markdown features
- Content quality issues

Usage:
    python scripts/validate_docs.py                      # Validate all docs
    python scripts/validate_docs.py --dir specifications # Validate specific directory
    python scripts/validate_docs.py --files spec1.md spec2.md # Validate specific files
    python scripts/validate_docs.py --fix                # Auto-fix common issues
    python scripts/validate_docs.py --verbose            # Detailed output
"""

import sys
import logging
from pathlib import Path
from typing import List, Optional
import click

# Add parent directory to path to import utils
sys.path.insert(0, str(Path(__file__).parent))

from utils.config_loader import load_config, get_project_root, ConfigError
from utils.markdown_parser import parse_document, ParseError
from utils.validators import (
    validate_document,
    auto_fix_document,
    ValidationResult,
    ValidationError
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def find_markdown_files(root_dir: Path, subdirectory: Optional[str] = None) -> List[Path]:
    """
    Find all markdown files in directory tree.

    Args:
        root_dir: Root directory to search from
        subdirectory: Optional subdirectory to limit search

    Returns:
        List of markdown file paths
    """
    search_dir = root_dir / subdirectory if subdirectory else root_dir

    if not search_dir.exists():
        logger.error(f"Directory not found: {search_dir}")
        return []

    markdown_files = []

    # Find all .md files, excluding certain directories
    exclude_dirs = {'.git', 'node_modules', 'venv', '.venv', '__pycache__'}

    for path in search_dir.rglob('*.md'):
        # Skip excluded directories
        if any(excluded in path.parts for excluded in exclude_dirs):
            continue

        # Skip README files at root level (they're space homepages, not docs)
        if path.name == 'README.md' and path.parent == root_dir:
            continue

        markdown_files.append(path)

    return sorted(markdown_files)


def print_validation_summary(results: List[ValidationResult], verbose: bool = False):
    """
    Print validation results summary.

    Args:
        results: List of validation results
        verbose: Show detailed output including warnings
    """
    total_docs = len(results)
    valid_docs = sum(1 for r in results if r.is_valid)
    total_errors = sum(len(r.errors) for r in results)
    total_warnings = sum(len(r.warnings) for r in results)

    print("\n" + "="*80)
    print("VALIDATION SUMMARY")
    print("="*80)

    # Overall stats
    print(f"\n📊 Documents validated: {total_docs}")
    print(f"✅ Passed: {valid_docs}")
    print(f"❌ Failed: {total_docs - valid_docs}")
    print(f"🔴 Total errors: {total_errors}")
    print(f"⚠️  Total warnings: {total_warnings}")

    # Show failed documents
    if total_errors > 0:
        print("\n" + "-"*80)
        print("FAILED DOCUMENTS")
        print("-"*80)

        for result in results:
            if not result.is_valid:
                print(f"\n❌ {result.document.file_path}")
                print(f"   Errors: {len(result.errors)}, Warnings: {len(result.warnings)}")

                # Show errors
                for error in result.errors:
                    print(f"   {error}")

                # Show warnings if verbose
                if verbose:
                    for warning in result.warnings:
                        print(f"   {warning}")

    # Show warnings for valid documents if verbose
    if verbose and total_warnings > 0:
        print("\n" + "-"*80)
        print("WARNINGS")
        print("-"*80)

        for result in results:
            if result.is_valid and len(result.warnings) > 0:
                print(f"\n⚠️  {result.document.file_path}")
                for warning in result.warnings:
                    print(f"   {warning}")

    print("\n" + "="*80 + "\n")


def validate_files(
    file_paths: List[Path],
    config,
    project_root: Path,
    fix_mode: bool = False,
    verbose: bool = False
) -> List[ValidationResult]:
    """
    Validate a list of markdown files.

    Args:
        file_paths: List of file paths to validate
        config: Configuration object
        project_root: Project root directory
        fix_mode: Enable auto-fix mode
        verbose: Show verbose output

    Returns:
        List of validation results
    """
    results = []

    for file_path in file_paths:
        try:
            # Parse document
            doc = parse_document(file_path)

            if verbose:
                logger.info(f"Validating {file_path.relative_to(project_root)}")

            # Auto-fix if requested
            if fix_mode:
                modified, fixes = auto_fix_document(doc, config)
                if modified:
                    logger.info(f"Auto-fixed {file_path.relative_to(project_root)}")
                    for fix in fixes:
                        logger.info(f"  - {fix}")

                    # TODO: Write fixed document back to file
                    # This requires serializing frontmatter + content back to file
                    logger.warning("Auto-fix identified issues but file writing not yet implemented")

            # Validate document
            result = validate_document(doc, config, project_root)
            results.append(result)

            # Print immediate feedback in verbose mode
            if verbose:
                if result.is_valid:
                    print(f"✅ {file_path.relative_to(project_root)}")
                else:
                    print(f"❌ {file_path.relative_to(project_root)} - {len(result.errors)} errors")
                    for error in result.errors:
                        print(f"   {error}")

        except ParseError as e:
            logger.error(f"Parse error in {file_path}: {e}")
            # Create a failed validation result
            from utils.markdown_parser import Document
            doc = Document(file_path, {}, "")
            result = ValidationResult(doc)
            result.add_error(None, f"Parse error: {e}")
            results.append(result)

        except Exception as e:
            logger.exception(f"Unexpected error validating {file_path}: {e}")
            from utils.markdown_parser import Document
            doc = Document(file_path, {}, "")
            result = ValidationResult(doc)
            result.add_error(None, f"Validation error: {e}")
            results.append(result)

    return results


@click.command()
@click.option(
    '--dir',
    'directory',
    type=str,
    help='Validate files in specific directory (relative to project root)'
)
@click.option(
    '--files',
    'file_list',
    multiple=True,
    type=click.Path(exists=True),
    help='Validate specific files (can specify multiple times)'
)
@click.option(
    '--fix',
    'fix_mode',
    is_flag=True,
    help='Auto-fix common issues (status formatting, date formats)'
)
@click.option(
    '--verbose',
    '-v',
    is_flag=True,
    help='Show detailed output including warnings'
)
@click.option(
    '--check',
    'check_mode',
    is_flag=True,
    help='Check mode: exit with code 1 if any errors found (for CI/CD)'
)
def main(directory: Optional[str], file_list: tuple, fix_mode: bool, verbose: bool, check_mode: bool):
    """
    Validate markdown documentation files.

    Checks for required frontmatter fields, valid values, broken links,
    Confluence compatibility, and content quality issues.
    """
    try:
        # Set logging level
        if verbose:
            logging.getLogger().setLevel(logging.DEBUG)

        # Load configuration
        logger.info("Loading configuration...")
        config = load_config()
        project_root = get_project_root()
        logger.info(f"Project root: {project_root}")
        logger.debug(f"Required fields: {config.required_fields}")
        logger.debug(f"Valid statuses: {config.valid_statuses}")

        # Determine which files to validate
        if file_list:
            # Validate specific files
            file_paths = [Path(f).resolve() for f in file_list]
            logger.info(f"Validating {len(file_paths)} specified files")
        else:
            # Find all markdown files
            logger.info("Finding markdown files...")
            file_paths = find_markdown_files(project_root, directory)
            logger.info(f"Found {len(file_paths)} markdown files")

        if not file_paths:
            logger.warning("No markdown files found to validate")
            sys.exit(0)

        # Validate files
        results = validate_files(
            file_paths,
            config,
            project_root,
            fix_mode=fix_mode,
            verbose=verbose
        )

        # Print summary
        print_validation_summary(results, verbose=verbose)

        # Exit with appropriate code
        if check_mode or any(not r.is_valid for r in results):
            # Any errors = exit 1
            failed_count = sum(1 for r in results if not r.is_valid)
            if failed_count > 0:
                logger.error(f"Validation failed: {failed_count} documents with errors")
                sys.exit(1)

        logger.info("✅ All documents passed validation")
        sys.exit(0)

    except ConfigError as e:
        logger.error(f"Configuration error: {e}")
        sys.exit(1)

    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
