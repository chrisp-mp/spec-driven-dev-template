"""
Markdown parsing utilities for documentation validation.
"""

from pathlib import Path
from typing import Dict, Any, Optional, Tuple
import re
import frontmatter
import logging

logger = logging.getLogger(__name__)


class ParseError(Exception):
    """Markdown parsing error."""
    pass


class Document:
    """Parsed markdown document with frontmatter and content."""

    def __init__(self, file_path: Path, metadata: Dict[str, Any], content: str):
        self.file_path = file_path
        self.metadata = metadata
        self.content = content
        self._lines = None

    @property
    def lines(self) -> list:
        """Get document content as list of lines."""
        if self._lines is None:
            self._lines = self.content.split('\n')
        return self._lines

    def __repr__(self):
        return f"Document({self.file_path.name})"


def parse_document(file_path: Path) -> Document:
    """
    Parse a markdown document with YAML frontmatter.

    Args:
        file_path: Path to markdown file

    Returns:
        Document object

    Raises:
        ParseError: If document cannot be parsed
    """
    try:
        logger.debug(f"Parsing {file_path}")

        with open(file_path, 'r', encoding='utf-8') as f:
            post = frontmatter.load(f)

        metadata = dict(post.metadata)
        content = post.content

        return Document(file_path, metadata, content)

    except frontmatter.YAMLError as e:
        raise ParseError(f"Invalid YAML frontmatter: {e}")
    except FileNotFoundError:
        raise ParseError(f"File not found: {file_path}")
    except Exception as e:
        raise ParseError(f"Error parsing document: {e}")


def extract_links(content: str) -> list:
    """
    Extract all markdown links from content.

    Args:
        content: Markdown content

    Returns:
        List of tuples (link_text, link_url, line_number)
    """
    links = []

    # Match markdown links: [text](url)
    pattern = r'\[([^\]]+)\]\(([^\)]+)\)'

    for line_num, line in enumerate(content.split('\n'), 1):
        for match in re.finditer(pattern, line):
            link_text = match.group(1)
            link_url = match.group(2)
            links.append((link_text, link_url, line_num))

    return links


def extract_code_blocks(content: str) -> list:
    """
    Extract all code blocks from content.

    Args:
        content: Markdown content

    Returns:
        List of tuples (language, code, line_number)
    """
    blocks = []

    # Match fenced code blocks: ```lang\ncode\n```
    pattern = r'^```(\w+)?\n(.*?)^```'

    for match in re.finditer(pattern, content, re.MULTILINE | re.DOTALL):
        language = match.group(1) or ''
        code = match.group(2)
        line_num = content[:match.start()].count('\n') + 1
        blocks.append((language, code, line_num))

    return blocks


def check_incompatible_features(content: str, features: list) -> list:
    """
    Check for Confluence-incompatible markdown features.

    Args:
        content: Markdown content
        features: List of feature names to check

    Returns:
        List of tuples (feature, line_number, snippet)
    """
    issues = []

    # Check for mermaid diagrams
    if 'mermaid' in features:
        for match in re.finditer(r'^```mermaid\n', content, re.MULTILINE):
            line_num = content[:match.start()].count('\n') + 1
            issues.append(('mermaid', line_num, '```mermaid'))

    # Check for LaTeX math
    if 'math' in features:
        # Block math: $$...$$
        for match in re.finditer(r'\$\$', content):
            line_num = content[:match.start()].count('\n') + 1
            issues.append(('math', line_num, '$$'))

        # Inline math: $...$
        for match in re.finditer(r'(?<!\$)\$(?!\$)(?!.*\$\$)', content):
            line_num = content[:match.start()].count('\n') + 1
            issues.append(('math', line_num, '$'))

    # Check for footnotes
    if 'footnotes' in features:
        for match in re.finditer(r'\[\^(\d+)\]', content):
            line_num = content[:match.start()].count('\n') + 1
            footnote = match.group(0)
            issues.append(('footnotes', line_num, footnote))

    # Check for definition lists
    if 'definition-lists' in features:
        for match in re.finditer(r'^\w+\n: ', content, re.MULTILINE):
            line_num = content[:match.start()].count('\n') + 1
            issues.append(('definition-lists', line_num, match.group(0).strip()))

    return issues


def extract_headings(content: str) -> list:
    """
    Extract all headings from content.

    Args:
        content: Markdown content

    Returns:
        List of tuples (level, text, line_number)
    """
    headings = []

    pattern = r'^(#{1,6})\s+(.+)$'

    for line_num, line in enumerate(content.split('\n'), 1):
        match = re.match(pattern, line)
        if match:
            level = len(match.group(1))
            text = match.group(2).strip()
            headings.append((level, text, line_num))

    return headings


def find_empty_sections(content: str) -> list:
    """
    Find sections with no content (heading followed immediately by another heading).

    Args:
        content: Markdown content

    Returns:
        List of tuples (section_name, line_number)
    """
    empty_sections = []
    headings = extract_headings(content)
    lines = content.split('\n')

    for i, (level, text, line_num) in enumerate(headings):
        # Check if next heading immediately follows (no content between)
        if i < len(headings) - 1:
            next_line_num = headings[i + 1][2]
            # Check lines between this heading and next
            between_lines = lines[line_num:next_line_num-1]
            # Remove empty lines and lines with only whitespace
            content_lines = [l for l in between_lines if l.strip()]

            if not content_lines:
                empty_sections.append((text, line_num))

    return empty_sections


def validate_tables(content: str) -> list:
    """
    Find potentially problematic tables (deeply nested, malformed).

    Args:
        content: Markdown content

    Returns:
        List of tuples (issue_type, line_number, description)
    """
    issues = []

    # Find tables (lines starting with |)
    in_table = False
    table_start = 0
    table_lines = []

    for line_num, line in enumerate(content.split('\n'), 1):
        stripped = line.strip()

        if stripped.startswith('|') and stripped.endswith('|'):
            if not in_table:
                in_table = True
                table_start = line_num
                table_lines = []
            table_lines.append(stripped)
        else:
            if in_table:
                # End of table, validate it
                if len(table_lines) > 50:
                    issues.append(('large_table', table_start,
                                 f'Large table ({len(table_lines)} rows) may not render well'))

                # Check for nested pipes (complex structure)
                for i, tline in enumerate(table_lines):
                    pipe_count = tline.count('|')
                    if pipe_count > 10:
                        issues.append(('complex_table', table_start + i,
                                     f'Complex table with {pipe_count} columns'))

                in_table = False
                table_lines = []

    return issues
