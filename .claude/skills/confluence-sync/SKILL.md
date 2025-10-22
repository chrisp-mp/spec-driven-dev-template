---
name: Confluence Sync
description: Syncs validated markdown documentation to Confluence spaces, converting markdown to Confluence storage format and managing page hierarchies. Use this skill when the user asks to sync docs to Confluence, publish documentation, update Confluence pages, or migrate documentation from markdown to Confluence.
allowed-tools: Read, Bash, Glob, Grep
---

# Confluence Sync Skill

This skill synchronizes validated markdown documentation to Confluence, converting markdown to Confluence storage format and maintaining proper page hierarchies.

## When to Use This Skill

Use this skill when:
- User asks to "sync to Confluence" or "publish docs"
- Documentation needs to be uploaded to Confluence
- User wants to update Confluence pages from markdown
- Migrating documentation from Git to Confluence
- Preparing for stakeholder review in Confluence
- Setting up automated documentation sync

## What This Skill Does

The Confluence sync skill:

1. **Converts Markdown to Confluence Format**
   - Transforms markdown to Confluence storage format (XHTML)
   - Handles headers, lists, tables, code blocks
   - Converts internal links to Confluence page links
   - Preserves formatting and structure

2. **Creates or Updates Pages**
   - Creates new pages if they don't exist
   - Updates existing pages with new content
   - Preserves page history in Confluence
   - Maintains version information

3. **Manages Page Hierarchy**
   - Creates parent-child relationships
   - Organizes pages in Confluence spaces
   - Respects frontmatter parent page settings
   - Builds table of contents

4. **Applies Metadata**
   - Sets page labels from frontmatter
   - Updates page properties
   - Assigns proper permissions
   - Links to related Jira issues

5. **Fixes Cross-References**
   - Resolves internal markdown links
   - Updates links to point to Confluence pages
   - Maintains link integrity
   - Handles missing page references

## Usage Examples

### Example 1: Dry-Run Sync (Safe Testing)

```bash
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --dry-run
```

Shows what would be synced without making changes. Always run this first!

### Example 2: Full Sync

```bash
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py
```

Syncs all documentation to Confluence.

### Example 3: Sync Specific Files

```bash
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --files specifications/features/my-feature.md
```

Syncs only the specified file(s).

### Example 4: Sync Specific Space

```bash
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --space SD
```

Syncs only documents for the specified Confluence space.

### Example 5: Force Update

```bash
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --force
```

Forces update even if content hasn't changed (useful for metadata updates).

### Example 6: Verbose Output

```bash
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --verbose
```

Shows detailed information about the sync process.

## Instructions for Claude

When the user asks you to sync documentation to Confluence, follow these steps:

1. **Prerequisite Check**
   ```bash
   # Verify environment variables are set
   echo "Checking Confluence credentials..."

   # Required:
   # CONFLUENCE_USERNAME
   # CONFLUENCE_API_TOKEN
   ```

2. **Validate Documentation First**
   ```bash
   # Always validate before syncing
   python .claude/skills/validate-docs/scripts/validate_docs.py
   ```
   If validation fails, fix errors before proceeding.

3. **Dry-Run Sync**
   ```bash
   # See what would be synced
   python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --dry-run --verbose
   ```
   Review the output with the user before proceeding.

4. **Execute Sync**
   ```bash
   # For specific files
   python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --files path/to/file.md

   # For all files
   python .claude/skills/confluence-sync/scripts/convert_to_confluence.py

   # With verbose output
   python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --verbose
   ```

5. **Verify Results**
   - Check sync summary output
   - Confirm pages created/updated
   - Verify no errors occurred
   - Provide Confluence page URLs to user

6. **Report to User**
   - Summarize what was synced
   - List created/updated pages with URLs
   - Report any errors or warnings
   - Suggest next steps

## Configuration

Confluence sync is configured in `.confluence/config.yml`:

```yaml
confluence:
  # Base URL of your Confluence instance
  url: "https://your-company.atlassian.net/wiki"

  # Cloud ID for API access
  cloud_id: "your-cloud-id"

  # API version
  api_version: "v2"

# Space Mappings
spaces:
  requirements:
    key: SD
    name: "Software Development"
    homepage: requirements/README.md
    parent_page: "Project Name - Requirements"

  specifications:
    key: SD
    name: "Software Development"
    homepage: specifications/README.md
    parent_page: "Project Name - Specifications"

# Sync Configuration
sync:
  # Dry run mode by default
  dry_run: true

  # Create missing pages
  create_missing: true

  # Update existing pages
  update_existing: true

  # Preserve Confluence page history
  preserve_history: true
```

## Environment Variables

Set these environment variables for authentication:

```bash
# Confluence credentials
export CONFLUENCE_USERNAME="your-email@company.com"
export CONFLUENCE_API_TOKEN="your-api-token"
```

To generate an API token:
1. Go to https://id.atlassian.com/manage-profile/security/api-tokens
2. Click "Create API token"
3. Give it a name (e.g., "Documentation Sync")
4. Copy the token and set as environment variable

## Markdown to Confluence Conversion

The skill converts markdown features to Confluence equivalents:

### Headers
```markdown
# H1 → <h1>
## H2 → <h2>
### H3 → <h3>
```

### Formatting
```markdown
**bold** → <strong>bold</strong>
*italic* → <em>italic</em>
`code` → <code>code</code>
```

### Lists
```markdown
- Item 1 → <ul><li>Item 1</li></ul>
1. Item 1 → <ol><li>Item 1</li></ol>
```

### Code Blocks
```markdown
```python
code
```
→ <ac:structured-macro ac:name="code">...</ac:structured-macro>
```

### Tables
```markdown
| A | B |
|---|---|
| 1 | 2 |
→ <table>...</table>
```

### Links
```markdown
[text](url) → <a href="url">text</a>
[Internal](path/to/doc.md) → <ac:link><ri:page ri:content-title="Page Title"/></ac:link>
```

### Callouts
```markdown
> **Note:** Text
→ <ac:structured-macro ac:name="info">...</ac:structured-macro>
```

## Page Hierarchy

Pages are organized based on:

1. **Space**: From frontmatter `confluence.space`
2. **Parent Page**: From frontmatter `confluence.parent`
3. **Directory Structure**: Mirrors file system organization

Example:
```
specifications/
├── README.md → "Specifications" (homepage)
├── features/
│   ├── _page.yml → "Features" (parent page)
│   └── my-feature.md → "My Feature" (child of Features)
```

## Frontmatter for Sync

Each document needs this frontmatter:

```yaml
---
confluence:
  space: SD                        # Confluence space key
  parent: "Features"               # Parent page title
  labels: [feature-spec, mvp]      # Page labels

title: "Feature: My Feature"
status: approved
---
```

## Common Sync Issues and Solutions

### Issue: Page Not Found

**Error**: `Parent page 'Features' not found in space SD`

**Solution**:
- Create the parent page first
- Check the parent page title is exact
- Verify space key is correct
- Create parent pages manually if needed

### Issue: Permission Denied

**Error**: `403 Forbidden: You don't have permission to create/update pages`

**Solution**:
- Verify API token has write access
- Check user has permission in Confluence space
- Verify space key is correct
- Contact Confluence admin for permissions

### Issue: Invalid Storage Format

**Error**: `Invalid Confluence storage format`

**Solution**:
- Check for unsupported markdown features
- Remove mermaid diagrams, LaTeX math
- Validate markdown compatibility first
- Review conversion logs for details

### Issue: Broken Links After Sync

**Error**: Links point to wrong pages or are broken

**Solution**:
- Ensure all linked pages are synced
- Use exact page titles in cross-references
- Run sync twice (first pass creates pages, second fixes links)
- Check link resolution in dry-run mode

## Sync Report Format

The sync script outputs:

1. **Pre-Sync Summary**
   ```
   Found 15 documents to sync:
   - 5 new pages to create
   - 8 pages to update
   - 2 unchanged pages (skipped)
   ```

2. **Sync Progress**
   ```
   [1/15] Creating page: "Feature: Task Management"
   ✓ Created: https://your-company.atlassian.net/wiki/spaces/SD/pages/12345

   [2/15] Updating page: "Architecture Overview"
   ✓ Updated: https://your-company.atlassian.net/wiki/spaces/SD/pages/67890
   ```

3. **Post-Sync Summary**
   ```
   Sync completed successfully!

   Results:
   - 5 pages created
   - 8 pages updated
   - 2 pages skipped
   - 0 errors

   Total time: 12.3 seconds
   ```

## Integration with CI/CD

Automated sync via GitHub Actions:

```yaml
# .github/workflows/confluence-sync.yml
name: Sync to Confluence
on:
  push:
    branches: [main]
    paths:
      - 'requirements/**/*.md'
      - 'specifications/**/*.md'

jobs:
  sync:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Sync to Confluence
        env:
          CONFLUENCE_USERNAME: ${{ secrets.CONFLUENCE_USERNAME }}
          CONFLUENCE_API_TOKEN: ${{ secrets.CONFLUENCE_API_TOKEN }}
        run: python .claude/skills/confluence-sync/scripts/convert_to_confluence.py
```

## Best Practices

1. **Always Validate First**
   - Run `.claude/skills/validate-docs/scripts/validate_docs.py` before syncing
   - Fix all validation errors
   - Address warnings

2. **Use Dry-Run Mode**
   - Test sync with `--dry-run` first
   - Review what would change
   - Verify page hierarchy

3. **Sync Incrementally**
   - Sync new features one at a time
   - Test with single files first
   - Gradually expand to full sync

4. **Preserve History**
   - Don't delete and recreate pages
   - Update existing pages
   - Keep Confluence version history

5. **Monitor Results**
   - Check Confluence after sync
   - Verify links work
   - Confirm formatting is correct
   - Review page hierarchy

## Troubleshooting

### Script Not Found

```bash
# Verify script location
ls -la scripts/convert_to_confluence.py

# Check current directory
pwd
```

### Authentication Errors

```bash
# Verify environment variables
echo $CONFLUENCE_USERNAME
echo $CONFLUENCE_API_TOKEN

# Test API connection
curl -u "$CONFLUENCE_USERNAME:$CONFLUENCE_API_TOKEN" \
  "https://your-company.atlassian.net/wiki/rest/api/space"
```

### Rate Limiting

If you hit API rate limits:
- Add delay between page updates
- Sync smaller batches
- Use `--files` to sync specific files
- Contact Atlassian for rate limit increase

## Related Skills

- **validate-docs**: Validates documentation before sync
- **doc-generator**: Creates documentation from templates

## Resources

- Configuration: `.confluence/config.yml`
- API Documentation: Atlassian Confluence REST API docs
- Troubleshooting: `docs/troubleshooting.md`

## Note

This skill requires the Confluence sync script to be fully implemented. The current project includes validation functionality but may need the conversion script (`convert_to_confluence.py`) to be created or completed.
