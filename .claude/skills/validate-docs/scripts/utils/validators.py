"""
Validation functions for markdown documents.
"""

from pathlib import Path
from typing import List, Tuple, Optional
from datetime import datetime
import re
import logging

from .markdown_parser import Document, extract_links, check_incompatible_features
from .config_loader import Config

logger = logging.getLogger(__name__)


class ValidationError:
    """Validation error with file, line, and message."""

    ERROR = 'error'
    WARNING = 'warning'

    def __init__(self, severity: str, file_path: Path, line: Optional[int],
                 message: str, field: Optional[str] = None):
        self.severity = severity
        self.file_path = file_path
        self.line = line
        self.message = message
        self.field = field

    def __str__(self):
        location = f"{self.file_path}"
        if self.line:
            location += f":{self.line}"

        severity = "⚠️" if self.severity == self.WARNING else "❌"

        return f"  {severity} {location}: {self.message}"

    def __repr__(self):
        return f"ValidationError({self.severity}, {self.file_path}:{self.line}, {self.message})"


class ValidationResult:
    """Result of document validation."""

    def __init__(self, document: Document):
        self.document = document
        self.errors: List[ValidationError] = []
        self.warnings: List[ValidationError] = []

    def add_error(self, line: Optional[int], message: str, field: Optional[str] = None):
        """Add an error to the result."""
        self.errors.append(ValidationError(
            ValidationError.ERROR,
            self.document.file_path,
            line,
            message,
            field
        ))

    def add_warning(self, line: Optional[int], message: str, field: Optional[str] = None):
        """Add a warning to the result."""
        self.warnings.append(ValidationError(
            ValidationError.WARNING,
            self.document.file_path,
            line,
            message,
            field
        ))

    @property
    def is_valid(self) -> bool:
        """Check if document passed validation (no errors)."""
        return len(self.errors) == 0

    @property
    def has_issues(self) -> bool:
        """Check if document has any issues (errors or warnings)."""
        return len(self.errors) > 0 or len(self.warnings) > 0

    def __str__(self):
        if self.is_valid:
            return f"✓ {self.document.file_path.name}"
        else:
            return f"✗ {self.document.file_path.name} ({len(self.errors)} errors, {len(self.warnings)} warnings)"


def validate_frontmatter(doc: Document, config: Config, result: ValidationResult):
    """
    Validate YAML frontmatter.

    Args:
        doc: Document to validate
        config: Configuration
        result: ValidationResult to add errors to
    """
    metadata = doc.metadata

    # Check required fields
    for field in config.required_fields:
        if field not in metadata:
            result.add_error(None, f"Missing required field '{field}'", field)
            continue

        value = metadata[field]

        # Validate specific fields
        if field == 'title':
            if not value or not isinstance(value, str):
                result.add_error(None, f"Field '{field}' must be a non-empty string", field)

        elif field == 'status':
            if value not in config.valid_statuses:
                result.add_error(
                    None,
                    f"Invalid status '{value}' (valid: {', '.join(config.valid_statuses)})",
                    field
                )

        elif field == 'confluence':
            if not isinstance(value, dict):
                result.add_error(None, f"Field '{field}' must be a dictionary", field)
            else:
                # Check confluence.space
                space = value.get('space')
                if not space:
                    result.add_error(None, "Missing required field 'confluence.space'", 'confluence.space')
                elif not config.is_valid_space(space):
                    result.add_error(
                        None,
                        f"Unknown confluence space '{space}' (valid: {', '.join(config.space_keys)})",
                        'confluence.space'
                    )

    # Validate date fields
    date_fields = ['created', 'last_updated', 'expires_at']
    for field in date_fields:
        if field in metadata:
            value = metadata[field]
            if not validate_iso_date(value):
                result.add_error(
                    None,
                    f"Invalid date format for '{field}': '{value}' (expected ISO 8601: YYYY-MM-DD)",
                    field
                )

    # Validate version if present
    if 'version' in metadata:
        version = metadata['version']
        if not validate_version(version):
            result.add_warning(None, f"Invalid version format: '{version}' (expected: X.Y or X.Y.Z)", 'version')


def validate_iso_date(date_value) -> bool:
    """
    Validate ISO 8601 date format (YYYY-MM-DD).

    Args:
        date_value: Date value to validate (string or datetime.date object)

    Returns:
        True if valid, False otherwise
    """
    # PyYAML may parse dates as datetime.date objects, which is valid
    if isinstance(date_value, datetime):
        return True

    from datetime import date as date_type
    if isinstance(date_value, date_type):
        return True

    if not isinstance(date_value, str):
        return False

    pattern = r'^\d{4}-\d{2}-\d{2}$'
    if not re.match(pattern, date_value):
        return False

    try:
        datetime.strptime(date_value, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validate_version(version_value) -> bool:
    """
    Validate version format (X.Y or X.Y.Z).

    Args:
        version_value: Version value to validate

    Returns:
        True if valid, False otherwise
    """
    if isinstance(version_value, (int, float)):
        return True

    if not isinstance(version_value, str):
        return False

    pattern = r'^\d+\.\d+(\.\d+)?$'
    return bool(re.match(pattern, version_value))


def validate_links(doc: Document, config: Config, result: ValidationResult, project_root: Path):
    """
    Validate internal markdown links.

    Args:
        doc: Document to validate
        config: Configuration
        result: ValidationResult to add errors to
        project_root: Project root directory
    """
    if not config.check_links:
        return

    links = extract_links(doc.content)
    doc_dir = doc.file_path.parent

    for link_text, link_url, line_num in links:
        # Skip external links (http://, https://, mailto:)
        if link_url.startswith(('http://', 'https://', 'mailto:', '#')):
            continue

        # Skip anchor links within same document
        if link_url.startswith('#'):
            continue

        # Remove anchor from URL
        link_url = link_url.split('#')[0]

        # Resolve relative path
        if link_url.startswith('/'):
            # Absolute path from project root
            target_path = project_root / link_url.lstrip('/')
        else:
            # Relative path from document directory
            target_path = (doc_dir / link_url).resolve()

        # Check if target exists
        if not target_path.exists():
            result.add_error(
                line_num,
                f"Broken link: {link_url} (target not found: {target_path})"
            )


def validate_confluence_compatibility(doc: Document, config: Config, result: ValidationResult):
    """
    Check for Confluence-incompatible markdown features.

    Args:
        doc: Document to validate
        config: Configuration
        result: ValidationResult to add errors to
    """
    if not config.check_compatibility:
        return

    issues = check_incompatible_features(doc.content, config.incompatible_features)

    for feature, line_num, snippet in issues:
        result.add_error(
            line_num,
            f"Unsupported feature '{feature}' detected: {snippet}\n"
            f"      Remove or convert to image before Confluence sync"
        )


def validate_content_quality(doc: Document, config: Config, result: ValidationResult):
    """
    Validate content quality (empty sections, etc.).

    Args:
        doc: Document to validate
        config: Configuration
        result: ValidationResult to add warnings to
    """
    # Check for very large documents
    line_count = len(doc.lines)
    if line_count > 10000:
        result.add_warning(
            None,
            f"Very large document ({line_count} lines). Consider splitting."
        )

    # Check for empty content
    if not doc.content.strip():
        result.add_warning(None, "Document has no content after frontmatter")

    # Check for TODO markers
    for line_num, line in enumerate(doc.lines, 1):
        if 'TODO' in line or 'FIXME' in line or 'XXX' in line:
            result.add_warning(line_num, f"TODO/FIXME marker found: {line.strip()}")


def validate_document(doc: Document, config: Config, project_root: Path) -> ValidationResult:
    """
    Run all validations on a document.

    Args:
        doc: Document to validate
        config: Configuration
        project_root: Project root directory

    Returns:
        ValidationResult
    """
    result = ValidationResult(doc)

    # Run all validators
    validate_frontmatter(doc, config, result)
    validate_links(doc, config, result, project_root)
    validate_confluence_compatibility(doc, config, result)
    validate_content_quality(doc, config, result)

    return result


def auto_fix_document(doc: Document, config: Config) -> Tuple[bool, List[str]]:
    """
    Auto-fix common issues in document frontmatter.

    Args:
        doc: Document to fix
        config: Configuration

    Returns:
        Tuple of (modified, list of fixes applied)
    """
    fixes = []
    modified = False
    metadata = doc.metadata

    # Fix status values (e.g., "in review" -> "in-review")
    if 'status' in metadata:
        status = metadata['status']
        if isinstance(status, str):
            fixed_status = status.lower().replace(' ', '-')
            if fixed_status in config.valid_statuses and fixed_status != status:
                metadata['status'] = fixed_status
                fixes.append(f"Fixed status: '{status}' -> '{fixed_status}'")
                modified = True

    # Fix date formats (e.g., "10/07/2025" -> "2025-10-07")
    date_fields = ['created', 'last_updated', 'expires_at']
    for field in date_fields:
        if field in metadata:
            value = metadata[field]
            if isinstance(value, str) and not validate_iso_date(value):
                # Try to parse and reformat common date formats
                fixed_date = try_parse_date(value)
                if fixed_date:
                    metadata[field] = fixed_date
                    fixes.append(f"Fixed {field} date: '{value}' -> '{fixed_date}'")
                    modified = True

    return modified, fixes


def try_parse_date(date_str: str) -> Optional[str]:
    """
    Try to parse a date string and return ISO format.

    Args:
        date_str: Date string to parse

    Returns:
        ISO formatted date string or None if cannot parse
    """
    formats = [
        '%m/%d/%Y',  # 10/07/2025
        '%d/%m/%Y',  # 07/10/2025
        '%Y/%m/%d',  # 2025/10/07
        '%m-%d-%Y',  # 10-07-2025
        '%d-%m-%Y',  # 07-10-2025
    ]

    for fmt in formats:
        try:
            dt = datetime.strptime(date_str, fmt)
            return dt.strftime('%Y-%m-%d')
        except ValueError:
            continue

    return None
