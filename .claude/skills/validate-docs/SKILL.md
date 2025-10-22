---
name: Validate Documentation
description: Validates markdown documentation files for proper frontmatter, metadata, cross-references, and Confluence compatibility. Use this skill when the user asks to validate documentation, check specs, verify markdown files, or ensure documentation quality before committing or syncing to Confluence.
allowed-tools: Read, Bash, Glob, Grep
---

# Validate Documentation Skill

This skill validates markdown documentation files to ensure they meet project standards and are ready for Confluence synchronization.

## When to Use This Skill

Use this skill when:
- User asks to "validate docs" or "check documentation"
- Before committing new or updated markdown files
- User wants to verify a spec is complete
- Preparing documentation for Confluence sync
- Checking for broken cross-references
- Ensuring metadata completeness

## What This Skill Does

The validation skill checks:

1. **Frontmatter Validation**
   - Required fields are present (title, status, confluence)
   - Valid YAML syntax
   - Valid status values (draft, in-review, approved, implemented, deprecated)
   - Proper date formatting

2. **Confluence Metadata**
   - Space key is specified
   - Parent page is defined (if applicable)
   - Labels are properly formatted

3. **Cross-Reference Validation**
   - All linked documents exist
   - Relative paths are correct
   - No broken internal links

4. **Markdown Compatibility**
   - No Confluence-incompatible features (mermaid, LaTeX math, footnotes)
   - Proper table formatting
   - Valid code block syntax

5. **Content Quality**
   - Required sections are present
   - No placeholder text in completed documents

## Usage Examples

### Example 1: Validate All Documentation

```bash
python .claude/skills/validate-docs/scripts/validate_docs.py
```

This validates all markdown files in the project and provides a summary report.

### Example 2: Validate Specific Files

```bash
python .claude/skills/validate-docs/scripts/validate_docs.py --files specifications/features/my-feature.md
```

Validates only the specified file(s).

### Example 3: Verbose Output

```bash
python .claude/skills/validate-docs/scripts/validate_docs.py --verbose
```

Shows detailed validation information for each file.

### Example 4: Auto-Fix Common Issues

```bash
python .claude/skills/validate-docs/scripts/validate_docs.py --fix
```

Automatically fixes common issues like:
- Normalizing date formats
- Fixing label formatting
- Correcting status casing

### Example 5: Validate Specific Directory

```bash
python .claude/skills/validate-docs/scripts/validate_docs.py --dir specifications/features
```

Validates all markdown files in the specified directory.

## Instructions for Claude

When the user asks you to validate documentation, follow these steps:

1. **Understand the Scope**
   - Ask if they want to validate all docs or specific files
   - Determine if they want auto-fix enabled
   - Check if they need verbose output

2. **Run the Validation Script**
   ```bash
   # For all docs
   python .claude/skills/validate-docs/scripts/validate_docs.py

   # For specific files
   python .claude/skills/validate-docs/scripts/validate_docs.py --files path/to/file.md

   # With auto-fix
   python .claude/skills/validate-docs/scripts/validate_docs.py --fix

   # Verbose mode
   python .claude/skills/validate-docs/scripts/validate_docs.py --verbose
   ```

3. **Interpret Results**
   - Exit code 0 = All validations passed
   - Exit code 1 = Validation errors found
   - Review error messages for specific issues

4. **Report to User**
   - Summarize validation results
   - List specific errors with file:line information
   - Suggest fixes for common issues
   - Offer to auto-fix if errors are fixable

5. **Follow Up Actions**
   - If errors found, offer to fix them
   - If auto-fix was used, show what was changed
   - Suggest running validation again after manual fixes

## Common Validation Errors and Fixes

### Missing Required Field

**Error**: `Missing required field: title`

**Fix**: Add the field to frontmatter:
```yaml
---
title: "Your Document Title"
---
```

### Invalid Status Value

**Error**: `Invalid status value: 'done'. Must be one of: draft, in-review, approved, implemented, deprecated`

**Fix**: Use a valid status:
```yaml
---
status: implemented
---
```

### Broken Cross-Reference

**Error**: `Broken link to: specifications/features/nonexistent.md`

**Fix**:
- Verify the file exists
- Check the path is correct relative to the current file
- Update the link to point to the correct file

### Confluence-Incompatible Markdown

**Error**: `Unsupported markdown feature: mermaid`

**Fix**:
- Remove mermaid diagrams or replace with images
- Avoid LaTeX math, use plain text or images
- Don't use footnotes, use inline citations instead

### Invalid YAML Syntax

**Error**: `Invalid YAML in frontmatter`

**Fix**:
- Check for proper indentation (use spaces, not tabs)
- Ensure colons have space after them
- Quote strings with special characters
- Validate YAML syntax online if needed

## Validation Script Location

The validation script is located at:
```
.claude/skills/validate-docs/scripts/validate_docs.py
```

It depends on utility modules in:
```
.claude/skills/validate-docs/scripts/utils/
├── config_loader.py    # Loads configuration
├── markdown_parser.py  # Parses markdown and frontmatter
├── validators.py       # Validation logic
└── __init__.py
```

## Configuration

Validation rules are configured in `.confluence/config.yml`:

```yaml
validation:
  # Required frontmatter fields
  required_fields:
    - title
    - status
    - confluence

  # Valid status values
  valid_statuses:
    - draft
    - in-review
    - approved
    - implemented
    - deprecated

  # Check for broken links
  check_links: true

  # Warn about Confluence-incompatible markdown
  check_compatibility: true

  # Incompatible markdown features
  incompatible_features:
    - mermaid
    - math
    - footnotes
    - definition-lists
```

## Output Format

The validation script outputs:

1. **Summary Statistics**
   - Total files validated
   - Files with errors
   - Files with warnings
   - Total issues found

2. **Detailed Error Messages**
   ```
   ERROR: specifications/features/my-feature.md:5
     Missing required field: confluence.space

   WARNING: requirements/business-requirements/req.md:23
     Cross-reference to nonexistent file: ../features/old.md
   ```

3. **Auto-Fix Report** (if --fix used)
   ```
   FIXED: specifications/features/my-feature.md
     - Normalized date format: created
     - Fixed status casing: Draft -> draft
   ```

## Integration with Git Workflow

This skill integrates with pre-commit hooks:

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: validate-docs
        name: Validate Documentation
        entry: python .claude/skills/validate-docs/scripts/validate_docs.py
        language: system
        files: \.md$
```

And with GitHub Actions:

```yaml
# .github/workflows/validate-docs.yml
name: Validate Documentation
on: [pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Validate docs
        run: python .claude/skills/validate-docs/scripts/validate_docs.py
```

## Best Practices

1. **Validate Early and Often**
   - Run validation before committing
   - Use pre-commit hooks for automatic validation
   - Validate in CI/CD pipeline

2. **Fix Issues Promptly**
   - Don't accumulate validation errors
   - Use auto-fix for simple issues
   - Address warnings before they become errors

3. **Keep Configuration Current**
   - Update validation rules as standards evolve
   - Add new required fields as needed
   - Document custom validation rules

4. **Use Verbose Mode for Debugging**
   - When validation fails unexpectedly
   - To understand why a file is valid/invalid
   - For learning validation rules

## Troubleshooting

### Script Not Found

If you get "script not found" error:
```bash
# Check you're in the project root
pwd

# Verify script exists
ls -la .claude/skills/validate-docs/scripts/validate_docs.py
```

### Import Errors

If you get Python import errors:
```bash
# Install dependencies
pip install -r requirements.txt

# Verify Python version (3.8+)
python --version
```

### Permission Denied

If you get permission errors:
```bash
# Make script executable
chmod +x .claude/skills/validate-docs/scripts/validate_docs.py
```

## Related Skills

- **confluence-sync**: Syncs validated documentation to Confluence
- **doc-generator**: Creates new documentation from templates

## Resources

- Configuration: `.confluence/config.yml`
- Templates: `templates/`
- Examples: `examples/`
- Documentation: `docs/user-guide.md`
