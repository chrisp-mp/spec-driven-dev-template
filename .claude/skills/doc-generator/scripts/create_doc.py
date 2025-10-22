#!/usr/bin/env python3
"""
Documentation Generator Script
Creates new documentation from templates with proper structure and metadata.

Usage:
  python create_doc.py --type <doc-type> --name <document-name> [--author <author>]
"""

import sys
import argparse
import os
from datetime import date
from pathlib import Path

# Template to destination mappings
TEMPLATE_MAP = {
    'brd': {
        'template': 'templates/requirement-template.md',
        'destination': 'requirements/business-requirements/{name}.md',
        'parent': 'HSBC Portal - Requirements'
    },
    'requirement': {
        'template': 'templates/requirement-template.md',
        'destination': 'requirements/functional-requirements/{name}.md',
        'parent': 'HSBC Portal - Requirements'
    },
    'feature': {
        'template': 'templates/feature-spec-template.md',
        'destination': 'specifications/features/{name}.md',
        'parent': 'HSBC Portal - Specifications'
    },
    'adr': {
        'template': 'templates/adr-template.md',
        'destination': 'specifications/architecture/adrs/{name}.md',
        'parent': 'Architecture Decisions'
    },
    'pattern': {
        'template': 'templates/technical-pattern-template.md',
        'destination': 'specifications/technical-patterns/{name}.md',
        'parent': 'Technical Patterns'
    }
}


def main():
    parser = argparse.ArgumentParser(
        description='Create new documentation from templates'
    )
    parser.add_argument(
        '--type',
        choices=['brd', 'requirement', 'feature', 'adr', 'pattern'],
        required=True,
        help='Type of document to create'
    )
    parser.add_argument(
        '--name',
        required=True,
        help='Name for the document (kebab-case)'
    )
    parser.add_argument(
        '--title',
        help='Document title (if different from name)'
    )
    parser.add_argument(
        '--author',
        default='Author Name',
        help='Author name'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Show what would be created without creating it'
    )

    args = parser.parse_args()

    # Get template info
    info = TEMPLATE_MAP[args.type]
    template_path = info['template']
    dest_path = info['destination'].format(name=args.name)

    print(f"Document Generator")
    print(f"==================")
    print(f"Type: {args.type}")
    print(f"Name: {args.name}")
    print(f"Template: {template_path}")
    print(f"Destination: {dest_path}")

    if args.dry_run:
        print("\n[DRY RUN] No files would be created")
        return 0

    # Check if template exists
    if not os.path.exists(template_path):
        print(f"\nError: Template not found: {template_path}")
        return 1

    # Check if destination already exists
    if os.path.exists(dest_path):
        print(f"\nError: Destination already exists: {dest_path}")
        print("Choose a different name or remove the existing file")
        return 1

    # Create destination directory if needed
    dest_dir = os.path.dirname(dest_path)
    os.makedirs(dest_dir, exist_ok=True)

    # Read template
    with open(template_path, 'r') as f:
        content = f.read()

    # Replace placeholders
    title = args.title or args.name.replace('-', ' ').title()
    today = date.today().isoformat()

    # Update frontmatter placeholders (this is a simple implementation)
    # In production, you'd want to properly parse and update YAML
    content = content.replace('{Author Name}', args.author)
    content = content.replace('{YYYY-MM-DD}', today)
    content = content.replace('{Title}', title)

    # Write new file
    with open(dest_path, 'w') as f:
        f.write(content)

    print(f"\n✓ Created: {dest_path}")
    print(f"\nNext steps:")
    print(f"1. Edit the file and fill in all sections")
    print(f"2. Validate: python .claude/skills/validate-docs/scripts/validate_docs.py --files {dest_path}")
    print(f"3. Commit: git add {dest_path} && git commit -m 'Add {args.type}: {title}'")

    return 0


if __name__ == '__main__':
    sys.exit(main())
