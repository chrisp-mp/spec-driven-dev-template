# Confluence Sync Skill

This skill provides complete functionality for syncing markdown documentation to Confluence, including:

- Full Confluence REST API v2 integration
- Markdown to Confluence storage format conversion
- Automatic page creation and updates
- Parent/child page hierarchy management
- Label management
- Cross-reference resolution
- Comprehensive error handling and reporting

## Features Implemented

### ✅ Confluence API Wrapper (`utils/confluence_api.py`)
- Authentication with username and API token
- Space operations (get space info)
- Page operations (create, update, get by title/ID)
- Label management
- Retry logic with rate limiting handling
- Comprehensive error handling

### ✅ Markdown Converter (`utils/markdown_converter.py`)
- Headers (H1-H6)
- Inline formatting (bold, italic, code, strikethrough)
- Fenced code blocks with syntax highlighting
- Lists (ordered and unordered)
- Tables
- Links (external and internal)
- Images
- Callouts/blockquotes (info, warning, tip macros)
- Horizontal rules
- Cross-reference resolution

### ✅ Main Sync Logic (`convert_to_confluence.py`)
- Document parsing with frontmatter
- Space-based organization
- Dry-run mode
- Force update option
- Selective sync (by file or space)
- Progress reporting
- Summary statistics

## Usage

### Prerequisites

1. **Confluence Access**
   - Confluence Cloud instance
   - Username (email)
   - API token

2. **Generate API Token**
   ```
   1. Go to https://id.atlassian.com/manage-profile/security/api-tokens
   2. Click "Create API token"
   3. Give it a name (e.g., "Documentation Sync")
   4. Copy the token
   ```

3. **Set Environment Variables**
   ```bash
   export CONFLUENCE_USERNAME="your-email@company.com"
   export CONFLUENCE_API_TOKEN="your-api-token"
   ```

### Basic Usage

```bash
# Dry run - see what would be synced
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --dry-run

# Sync all documentation
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py

# Sync specific files
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py \
  --files requirements/business-requirements/my-brd.md

# Sync specific space
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --space SD

# Force update (even if unchanged)
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --force

# Verbose output
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --verbose
```

### Using with Claude

Simply ask:
```
"Sync my documentation to Confluence"
"Publish the requirements to Confluence"
"Update Confluence with the latest specs"
```

## Document Requirements

Each document must have proper frontmatter:

```yaml
---
title: "My Document Title"
status: draft
confluence:
  space: SD                        # Confluence space key
  parent: "Parent Page Title"      # Optional parent page
  labels: [documentation, draft]   # Optional labels
---
```

## Output

### Success
```
2025-10-22 15:11:11,757 - __main__ - INFO - Starting Confluence sync...
2025-10-22 15:11:11,757 - __main__ - INFO - Project root: /path/to/project
2025-10-22 15:11:11,757 - __main__ - INFO - Found 5 files to sync
2025-10-22 15:11:11,758 - __main__ - INFO - Syncing 5 documents...

Processing space: SD
  Syncing: My First Document
    Created: https://yoursite.atlassian.net/wiki/pages/123456
  Syncing: My Second Document
    Updated: https://yoursite.atlassian.net/wiki/pages/123457

================================================================================
SYNC SUMMARY
================================================================================
Pages created:  3
Pages updated:  2
Pages skipped:  0
Errors:         0
================================================================================
```

### Dry Run
```
[DRY RUN] Syncing 5 documents...

Processing space: SD
  Syncing: My First Document
    [DRY RUN] Would sync to space SD, parent: Requirements
```

## Error Handling

The script handles:
- ✅ Authentication failures
- ✅ Rate limiting (automatic retry with backoff)
- ✅ Missing spaces
- ✅ Missing parent pages
- ✅ Network timeouts
- ✅ Invalid markdown
- ✅ Missing frontmatter

## Architecture

### Component Structure
```
confluence-sync/
├── SKILL.md                          # Skill definition for Claude
├── README.md                         # This file
└── scripts/
    ├── convert_to_confluence.py      # Main sync script
    └── utils/
        ├── confluence_api.py         # Confluence REST API wrapper
        ├── markdown_converter.py     # Markdown to Confluence converter
        ├── config_loader.py          # Configuration loader
        └── markdown_parser.py        # Markdown parsing utilities
```

### Sync Flow

1. **Load Configuration**
   - Read `.confluence/config.yml`
   - Get Confluence URL, space mappings
   - Load validation rules

2. **Find Documents**
   - Scan `requirements/` and `specifications/`
   - Filter by space if specified
   - Parse frontmatter

3. **Group by Space**
   - Organize documents by Confluence space
   - Verify spaces exist

4. **Convert & Sync**
   - For each document:
     - Convert markdown to Confluence format
     - Check if page exists
     - Create or update page
     - Apply labels
     - Track statistics

5. **Report Results**
   - Print summary
   - Return exit code

## Markdown Support

### ✅ Fully Supported
- Headers (H1-H6)
- Bold, italic, code
- Unordered lists
- Ordered lists
- Tables
- Code blocks with syntax highlighting
- Links (external)
- Images (via URL)
- Blockquotes → Info macros
- Horizontal rules

### ⚠️ Partial Support
- Internal links (requires cross-reference resolution)
- Nested lists (basic support)
- Mixed formatting (may require testing)

### ❌ Not Supported
- Mermaid diagrams (remove before sync)
- LaTeX math (convert to images)
- Footnotes (use inline citations)
- Definition lists (use regular lists)
- Task lists (use regular lists)

## Configuration

The script uses `.confluence/config.yml`:

```yaml
confluence:
  url: "https://yoursite.atlassian.net/wiki"
  cloud_id: "your-cloud-id"
  timeout: 30
  max_retries: 3
  retry_delay: 2

spaces:
  requirements:
    key: SD
    name: "Software Development"
    parent_page: "Project Requirements"

  specifications:
    key: SD
    name: "Software Development"
    parent_page: "Project Specifications"
```

## Troubleshooting

### Authentication Errors
```
Error: Confluence credentials not provided
```
**Fix**: Set environment variables:
```bash
export CONFLUENCE_USERNAME="your-email@company.com"
export CONFLUENCE_API_TOKEN="your-api-token"
```

### Space Not Found
```
Error: HTTP 404: Space 'XYZ' not found
```
**Fix**:
- Verify space key in configuration
- Check space exists in Confluence
- Verify you have access to the space

### Parent Page Not Found
```
Warning: Parent page 'Requirements' not found
```
**Fix**:
- Create parent page manually in Confluence
- Or remove parent from frontmatter

### Rate Limiting
```
Warning: Rate limited. Retrying after 2s...
```
**Fix**: This is handled automatically. If persistent:
- Reduce number of concurrent operations
- Increase retry delay in config

## Development

### Running Tests
```bash
# Test with dry-run
python convert_to_confluence.py --dry-run --verbose

# Test specific file
python convert_to_confluence.py \
  --files examples/feature-spec-example.md \
  --dry-run
```

### Adding Features

To extend the converter:
1. Add conversion method to `markdown_converter.py`
2. Call it in `convert()` method
3. Test with sample markdown
4. Update this README

## Integration

### With Claude Code
The skill is automatically available when using Claude Code.

### With GitHub Actions
```yaml
- name: Sync to Confluence
  env:
    CONFLUENCE_USERNAME: ${{ secrets.CONFLUENCE_USERNAME }}
    CONFLUENCE_API_TOKEN: ${{ secrets.CONFLUENCE_API_TOKEN }}
  run: python .claude/skills/confluence-sync/scripts/convert_to_confluence.py
```

### With Pre-commit Hooks
```yaml
- repo: local
  hooks:
    - id: confluence-sync
      name: Sync to Confluence
      entry: python .claude/skills/confluence-sync/scripts/convert_to_confluence.py
      language: system
      pass_filenames: false
      always_run: true
```

## Performance

- **Small projects** (< 50 docs): ~10-30 seconds
- **Medium projects** (50-200 docs): ~30-120 seconds
- **Large projects** (> 200 docs): ~2-5 minutes

Performance depends on:
- Number of documents
- Confluence API response time
- Network latency
- Rate limiting

## Security

- ✅ Credentials via environment variables (not hardcoded)
- ✅ HTTPS for all API calls
- ✅ HTTP Basic Auth with API tokens
- ✅ No credentials logged
- ✅ Secure error handling

## License

Same as project license.

## Support

For issues or questions:
1. Check this README
2. Review SKILL.md for usage examples
3. Check logs with `--verbose` flag
4. Review Confluence API documentation

## Version

Current version: 1.0.0 (Complete implementation ready for use)
