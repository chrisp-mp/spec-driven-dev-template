"""
Markdown to Confluence storage format converter.
"""

import re
import html
import logging
from typing import Dict, List, Tuple, Optional

logger = logging.getLogger(__name__)


class MarkdownConverter:
    """
    Converts markdown to Confluence storage format (XHTML).
    """

    def __init__(self):
        self.page_map = {}  # Maps markdown file paths to Confluence page IDs

    def set_page_map(self, page_map: Dict[str, str]):
        """
        Set mapping of markdown file paths to Confluence page IDs.

        Args:
            page_map: Dictionary mapping file paths to page IDs
        """
        self.page_map = page_map

    def convert(self, markdown: str, metadata: Dict = None) -> str:
        """
        Convert markdown to Confluence storage format.

        Args:
            markdown: Markdown content
            metadata: Document metadata (frontmatter)

        Returns:
            Confluence storage format (XHTML)
        """
        logger.debug("Converting markdown to Confluence format")

        content = markdown

        # Process in order of specificity
        content = self._convert_code_blocks(content)
        content = self._convert_tables(content)
        content = self._convert_callouts(content)
        content = self._convert_headers(content)
        content = self._convert_lists(content)
        content = self._convert_links(content)
        content = self._convert_images(content)
        content = self._convert_inline_formatting(content)
        content = self._convert_horizontal_rules(content)

        # Wrap in div
        content = f'<div>{content}</div>'

        logger.debug("Conversion complete")
        return content

    def _convert_headers(self, content: str) -> str:
        """Convert markdown headers to HTML headers."""
        lines = []

        for line in content.split('\n'):
            # Match ATX-style headers: # Header
            match = re.match(r'^(#{1,6})\s+(.+)$', line)
            if match:
                level = len(match.group(1))
                text = match.group(2).strip()
                lines.append(f'<h{level}>{self._escape_html(text)}</h{level}>')
            else:
                lines.append(line)

        return '\n'.join(lines)

    def _convert_inline_formatting(self, content: str) -> str:
        """Convert inline formatting (bold, italic, code)."""
        # Bold: **text** or __text__
        content = re.sub(
            r'\*\*(.+?)\*\*',
            r'<strong>\1</strong>',
            content
        )
        content = re.sub(
            r'__(.+?)__',
            r'<strong>\1</strong>',
            content
        )

        # Italic: *text* or _text_ (but not in middle of words)
        content = re.sub(
            r'(?<!\w)\*([^\*]+?)\*(?!\w)',
            r'<em>\1</em>',
            content
        )
        content = re.sub(
            r'(?<!\w)_([^_]+?)_(?!\w)',
            r'<em>\1</em>',
            content
        )

        # Inline code: `code`
        content = re.sub(
            r'`([^`]+)`',
            r'<code>\1</code>',
            content
        )

        # Strikethrough: ~~text~~
        content = re.sub(
            r'~~(.+?)~~',
            r'<del>\1</del>',
            content
        )

        return content

    def _convert_code_blocks(self, content: str) -> str:
        """Convert fenced code blocks to Confluence code macros."""
        def replace_code_block(match):
            language = match.group(1) or ''
            code = match.group(2).strip()

            # Escape HTML in code
            code = self._escape_html(code)

            return (
                f'<ac:structured-macro ac:name="code">'
                f'<ac:parameter ac:name="language">{language}</ac:parameter>'
                f'<ac:plain-text-body><![CDATA[{code}]]></ac:plain-text-body>'
                f'</ac:structured-macro>'
            )

        # Match fenced code blocks: ```language\ncode\n```
        pattern = r'```(\w*)\n(.*?)\n```'
        content = re.sub(pattern, replace_code_block, content, flags=re.DOTALL)

        return content

    def _convert_lists(self, content: str) -> str:
        """Convert markdown lists to HTML lists."""
        lines = content.split('\n')
        result = []
        in_list = False
        list_type = None
        list_items = []

        def flush_list():
            nonlocal in_list, list_type, list_items
            if in_list and list_items:
                tag = 'ul' if list_type == 'unordered' else 'ol'
                result.append(f'<{tag}>')
                result.extend(list_items)
                result.append(f'</{tag}>')
                list_items = []
                in_list = False
                list_type = None

        for line in lines:
            # Unordered list: - item or * item
            ul_match = re.match(r'^[\-\*]\s+(.+)$', line)
            # Ordered list: 1. item
            ol_match = re.match(r'^\d+\.\s+(.+)$', line)

            if ul_match:
                if not in_list or list_type != 'unordered':
                    flush_list()
                    in_list = True
                    list_type = 'unordered'
                item_text = ul_match.group(1)
                list_items.append(f'<li>{item_text}</li>')

            elif ol_match:
                if not in_list or list_type != 'ordered':
                    flush_list()
                    in_list = True
                    list_type = 'ordered'
                item_text = ol_match.group(1)
                list_items.append(f'<li>{item_text}</li>')

            else:
                flush_list()
                result.append(line)

        flush_list()  # Flush any remaining list
        return '\n'.join(result)

    def _convert_tables(self, content: str) -> str:
        """Convert markdown tables to Confluence tables."""
        lines = content.split('\n')
        result = []
        in_table = False
        table_rows = []

        def is_table_row(line):
            return '|' in line and not line.strip().startswith('|---')

        def is_separator_row(line):
            return re.match(r'^\|[\s\-\|:]+\|$', line.strip())

        def flush_table():
            nonlocal in_table, table_rows
            if in_table and table_rows:
                result.append('<table>')
                result.append('<tbody>')

                for i, row in enumerate(table_rows):
                    cells = [cell.strip() for cell in row.split('|')[1:-1]]
                    result.append('<tr>')

                    # First row is header
                    tag = 'th' if i == 0 else 'td'
                    for cell in cells:
                        result.append(f'<{tag}>{cell}</{tag}>')

                    result.append('</tr>')

                result.append('</tbody>')
                result.append('</table>')

                table_rows = []
                in_table = False

        for line in lines:
            if is_table_row(line):
                if not is_separator_row(line):
                    in_table = True
                    table_rows.append(line)
            else:
                flush_table()
                result.append(line)

        flush_table()  # Flush any remaining table
        return '\n'.join(result)

    def _convert_links(self, content: str) -> str:
        """Convert markdown links to HTML/Confluence links."""
        def replace_link(match):
            text = match.group(1)
            url = match.group(2)

            # Check if it's an internal link (relative path)
            if self._is_internal_link(url):
                # Try to resolve to Confluence page
                page_id = self.page_map.get(url)

                if page_id:
                    # Link to Confluence page
                    return (
                        f'<ac:link>'
                        f'<ri:page ri:content-title="{text}"/>'
                        f'<ac:plain-text-link-body><![CDATA[{text}]]></ac:plain-text-link-body>'
                        f'</ac:link>'
                    )
                else:
                    # Unresolved internal link - keep as text
                    logger.warning(f"Unresolved internal link: {url}")
                    return f'{text} (link: {url})'
            else:
                # External link
                return f'<a href="{url}">{text}</a>'

        # Match markdown links: [text](url)
        pattern = r'\[([^\]]+)\]\(([^\)]+)\)'
        content = re.sub(pattern, replace_link, content)

        return content

    def _convert_images(self, content: str) -> str:
        """Convert markdown images to Confluence image macros."""
        def replace_image(match):
            alt_text = match.group(1)
            url = match.group(2)

            # For now, just create a simple image tag
            # In production, you might want to upload images as attachments
            return (
                f'<ac:image>'
                f'<ri:url ri:value="{url}"/>'
                f'</ac:image>'
            )

        # Match markdown images: ![alt](url)
        pattern = r'!\[([^\]]*)\]\(([^\)]+)\)'
        content = re.sub(pattern, replace_image, content)

        return content

    def _convert_callouts(self, content: str) -> str:
        """Convert blockquotes to Confluence info/warning macros."""
        lines = content.split('\n')
        result = []
        in_callout = False
        callout_lines = []
        callout_type = 'info'

        def flush_callout():
            nonlocal in_callout, callout_lines, callout_type
            if in_callout and callout_lines:
                callout_content = '\n'.join(callout_lines)

                result.append(
                    f'<ac:structured-macro ac:name="{callout_type}">'
                    f'<ac:rich-text-body>{callout_content}</ac:rich-text-body>'
                    f'</ac:structured-macro>'
                )

                callout_lines = []
                in_callout = False
                callout_type = 'info'

        for line in lines:
            if line.startswith('> '):
                content_line = line[2:]

                # Detect callout type
                if content_line.startswith('**Note:**'):
                    callout_type = 'info'
                    content_line = content_line.replace('**Note:**', '').strip()
                elif content_line.startswith('**Warning:**'):
                    callout_type = 'warning'
                    content_line = content_line.replace('**Warning:**', '').strip()
                elif content_line.startswith('**Tip:**'):
                    callout_type = 'tip'
                    content_line = content_line.replace('**Tip:**', '').strip()

                in_callout = True
                if content_line:
                    callout_lines.append(content_line)

            else:
                flush_callout()
                result.append(line)

        flush_callout()  # Flush any remaining callout
        return '\n'.join(result)

    def _convert_horizontal_rules(self, content: str) -> str:
        """Convert horizontal rules."""
        # Convert markdown horizontal rules to HTML <hr>
        content = re.sub(r'^---+$', '<hr/>', content, flags=re.MULTILINE)
        content = re.sub(r'^\*\*\*+$', '<hr/>', content, flags=re.MULTILINE)
        return content

    def _is_internal_link(self, url: str) -> bool:
        """Check if a URL is an internal link."""
        # Internal links are relative paths or start with ../
        return not url.startswith(('http://', 'https://', 'mailto:', '#'))

    def _escape_html(self, text: str) -> str:
        """Escape HTML special characters."""
        return html.escape(text)
