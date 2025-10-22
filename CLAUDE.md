# Claude Code Instructions - Project Documentation System

## Context

You are building a comprehensive documentation system for AI-first software development projects. This system enables teams to work in a git-native markdown environment during development, then seamlessly migrate to Jira/Confluence when ready. It also provides automated governance reporting for traditional consultancies who expect Excel and PowerPoint deliverables.

## Your Role

Build out this project step by step, following the requirements in `requirements.md`. Create a production-ready system with proper error handling, logging, and documentation.

## Project Structure to Create

```
project-docs/
├── .confluence/
│   └── config.yml                    # Confluence and Microsoft 365 configuration
├── .github/
│   ├── workflows/
│   │   ├── validate-docs.yml        # Validate markdown on PR
│   │   └── confluence-sync.yml      # Sync to Confluence on merge
│   └── ISSUE_TEMPLATE/
│       └── feature-spec.md          # Issue template for features
├── scripts/
│   ├── __init__.py
│   ├── validate_docs.py             # Validation script
│   ├── convert_to_confluence.py     # Conversion and sync script
│   ├── sync_github_sharepoint.py    # Microsoft 365 integration
│   └── utils/
│       ├── __init__.py
│       ├── markdown_parser.py       # Markdown parsing utilities
│       └── confluence_api.py        # Confluence API wrapper
├── templates/
│   ├── feature-spec-template.md     # Feature specification template
│   ├── adr-template.md              # Architecture decision record template
│   ├── requirement-template.md      # Business requirement template
│   ├── technical-pattern-template.md # Technical pattern template
│   ├── ppt/
│   │   └── Weekly_Status_Report_Template.pptx  # PowerPoint template
│   └── excel/
│       ├── Budget_Tracker_Template.xlsx
│       └── Feature_Tracker_Template.xlsx
├── requirements/
│   ├── _space.yml                   # Confluence space metadata
│   ├── README.md                    # Space homepage
│   ├── business-requirements/
│   │   ├── _page.yml               # Parent page metadata
│   │   └── .gitkeep
│   └── functional-requirements/
│       ├── _page.yml
│       └── .gitkeep
├── specifications/
│   ├── _space.yml
│   ├── README.md
│   ├── architecture/
│   │   ├── _page.yml
│   │   ├── system-overview.md
│   │   └── adrs/
│   │       ├── _page.yml
│   │       └── .gitkeep
│   ├── features/
│   │   ├── _page.yml
│   │   └── .gitkeep
│   └── technical-patterns/
│       ├── _page.yml
│       └── .gitkeep
├── examples/
│   ├── feature-spec-example.md      # Filled-out example
│   ├── adr-example.md
│   └── requirement-example.md
├── docs/
│   ├── setup-guide.md               # Setup and installation
│   ├── user-guide.md                # How to create specs
│   ├── developer-guide.md           # How to modify scripts
│   ├── api-configuration.md         # API setup instructions
│   └── troubleshooting.md           # Common issues
├── .pre-commit-config.yaml          # Pre-commit hooks (optional)
├── .gitignore
├── requirements.txt                 # Python dependencies
├── README.md                        # Main project README
└── LICENSE
```

## Implementation Plan

### Phase 1: Foundation (Build First)

1. **Create Directory Structure**
   - Set up all folders and placeholder files
   - Add .gitkeep files to empty directories
   - Create proper .gitignore

2. **Create Configuration Files**
   - `.confluence/config.yml` - with space mappings, field mappings, user mappings
   - `_space.yml` files for each documentation space
   - `_page.yml` files for parent pages

3. **Create Templates**
   - `feature-spec-template.md` - comprehensive with all sections from requirements
   - `adr-template.md` - architecture decision record format
   - `requirement-template.md` - business requirements format
   - `technical-pattern-template.md` - reusable pattern documentation
   - Include proper YAML frontmatter in each

4. **Create Example Documents**
   - Fill out one complete example of each template
   - Show proper cross-referencing
   - Demonstrate all markdown features

### Phase 2: Validation System

1. **Build `validate_docs.py`**
   ```python
   Key functions:
   - validate_document(filepath) - validate single doc
   - validate_frontmatter(metadata) - check required fields
   - validate_confluence_metadata(conf_data) - check confluence settings
   - check_cross_references(content, base_path) - verify links exist
   - validate_markdown_compatibility(content) - check for unsupported features
   - validate_all_docs(root_dir) - recursive validation
   - main() - CLI interface with arguments
   ```

   Requirements:
   - Use python-frontmatter library
   - Return structured errors with file:line information
   - Support --fix flag for auto-fixable issues
   - Support --verbose flag for detailed output
   - Exit code 0 for success, 1 for errors

2. **Create Pre-commit Hook** (optional)
   - `.pre-commit-config.yaml`
   - Run validation on staged .md files

3. **Create GitHub Actions**
   - `.github/workflows/validate-docs.yml`
   - Trigger on PR with changes to `**/*.md`
   - Comment on PR with validation errors

### Phase 3: Confluence Conversion

1. **Build Confluence API Wrapper** (`scripts/utils/confluence_api.py`)
   ```python
   Class: ConfluenceClient
   Methods:
   - __init__(base_url, username, api_token)
   - get_page_by_title(space_key, title)
   - create_page(space_key, title, content, parent_id=None)
   - update_page(page_id, title, content)
   - add_labels(page_id, labels)
   - get_space(space_key)
   - search_pages(space_key, query)
   ```

2. **Build Markdown Converter** (`scripts/utils/markdown_parser.py`)
   ```python
   Class: MarkdownToConfluence
   Methods:
   - convert(markdown_content, metadata) -> confluence_html
   - convert_headers(content)
   - convert_formatting(content) - bold, italic, code
   - convert_code_blocks(content)
   - convert_tables(content)
   - convert_lists(content)
   - convert_links(content, page_map) - handle cross-refs
   - convert_images(content)
   - convert_callouts(content) - info/warning/tip boxes
   ```

3. **Build Main Conversion Script** (`scripts/convert_to_confluence.py`)
   ```python
   Class: ConfluenceImporter
   Methods:
   - __init__(confluence_client, config)
   - import_document(filepath)
   - import_directory(root_dir)
   - create_page_hierarchy()
   - fix_cross_references() - second pass
   - generate_report() - what was created/updated
   
   Features:
   - Progress indicator
   - Dry-run mode (--dry-run flag)
   - Selective sync (--files flag)
   - Error recovery (continue on error, report at end)
   ```

4. **Create GitHub Action**
   - `.github/workflows/confluence-sync.yml`
   - Trigger on push to main for doc changes
   - Store secrets for Confluence API
   - Send notification on completion

### Phase 4: Microsoft Integration (Optional)

1. **SharePoint Integration** (`scripts/sync_github_sharepoint.py`)
   ```python
   Functions:
   - authenticate_graph_api()
   - create_sharepoint_lists() - initial setup
   - update_feature_tracker(github_issue_data)
   - update_sprint_summary(sprint_data)
   - update_raid_log(raid_items)
   - update_budget_tracking(budget_data)
   ```

2. **Report Generation**
   ```python
   Functions:
   - generate_powerpoint_report(template_path, data)
   - generate_excel_report(template_path, data)
   - upload_to_sharepoint(file_path, folder)
   - send_teams_notification(channel, message)
   ```

3. **Azure Function or GitHub Action**
   - Webhook receiver for GitHub events
   - Scheduled reports (weekly)

## Key Implementation Details

### YAML Frontmatter Structure

Every document should support this frontmatter:

```yaml
---
# Jira/Confluence Metadata
confluence:
  space: PROJSPECS              # Confluence space key
  parent: Features              # Parent page title
  labels: [feature-spec, mvp]   # Page labels
  
jira:
  project: PROJ                 # Jira project key
  issue_type: Epic              # Issue type
  components: [Backend, API]    # Components
  labels: [feature, mvp]        # Issue labels
  custom_fields:
    deliverable: "D1.2"
    work_package: "WP1"
    complexity: 5
    estimated_hours: 40

# Document Metadata
title: "Feature: Task Management"
status: draft                   # draft, in-review, approved, implemented
version: 1.0
author: John Doe
created: 2025-10-07
last_updated: 2025-10-07
reviewers: [Jane Smith, Bob Johnson]
related_docs:
  - specifications/architecture/system-overview
  - requirements/functional-requirements/task-management
---
```

### Error Handling Patterns

All scripts should follow this pattern:

```python
import logging
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

try:
    # Main logic
    result = do_something()
    logger.info(f"Success: {result}")
    sys.exit(0)
except ValidationError as e:
    logger.error(f"Validation failed: {e}")
    sys.exit(1)
except APIError as e:
    logger.error(f"API call failed: {e}")
    sys.exit(1)
except Exception as e:
    logger.exception(f"Unexpected error: {e}")
    sys.exit(1)
```

### Configuration File Format

`.confluence/config.yml`:

```yaml
# Confluence Configuration
confluence:
  url: "https://yourcompany.atlassian.net/wiki"
  # Credentials stored in environment variables:
  # CONFLUENCE_USERNAME
  # CONFLUENCE_API_TOKEN

# Space Mappings
spaces:
  requirements:
    key: PROJREQ
    name: "Project Requirements"
    homepage: requirements/README.md
    
  specifications:
    key: PROJSPECS
    name: "Project Specifications"
    homepage: specifications/README.md

# Jira Field Mappings (custom field IDs)
jira_field_mappings:
  deliverable: customfield_10001
  work_package: customfield_10002
  complexity: customfield_10003
  estimated_hours: customfield_10004
  actual_hours: customfield_10005

# Label Transformations
label_mappings:
  mvp: "MVP-Phase1"
  backend: "Component-Backend"
  frontend: "Component-Frontend"

# User Mappings (for @mentions)
user_mappings:
  "John Doe": "john.doe@company.com"
  "Jane Smith": "jane.smith@company.com"

# Microsoft 365 (Optional)
microsoft:
  tenant_id: "your-tenant-id"
  sharepoint:
    site_url: "https://yourcompany.sharepoint.com/sites/ProjectSite"
    site_id: "site-id"
    lists:
      feature_tracker: "Feature Tracker"
      sprint_summary: "Sprint Summary"
      raid_log: "RAID Log"
      budget_tracking: "Budget Tracking"
  teams:
    webhook_url: "teams-webhook-url"
```

## CLI Interface Requirements

### validate_docs.py

```bash
# Basic validation
python .claude/skills/validate-docs/scripts/validate_docs.py

# Validate specific directory
python .claude/skills/validate-docs/scripts/validate_docs.py --dir specifications/features

# Verbose output
python .claude/skills/validate-docs/scripts/validate_docs.py --verbose

# Auto-fix common issues
python .claude/skills/validate-docs/scripts/validate_docs.py --fix

# Check specific files
python .claude/skills/validate-docs/scripts/validate_docs.py --files spec1.md spec2.md
```

### convert_to_confluence.py

```bash
# Full sync (dry-run)
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --dry-run

# Full sync (for real)
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py

# Sync specific space
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --space PROJSPECS

# Sync specific files
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --files specifications/features/task-management.md

# Force update (even if content unchanged)
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --force

# Verbose output
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --verbose
```

## Testing Requirements

1. **Unit Tests** (pytest)
   - Test markdown parsing functions
   - Test frontmatter validation
   - Test Confluence API wrapper
   - Test link resolution

2. **Integration Tests**
   - Test full document conversion
   - Test API calls (with mock server)
   - Test cross-reference resolution

3. **Example Documents**
   - Must pass validation
   - Must convert successfully
   - Must demonstrate all features

## Documentation Requirements

### README.md (Main)
- Project overview
- Quick start guide
- Installation instructions
- Basic usage examples
- Links to detailed docs

### docs/setup-guide.md
- Prerequisites (Python version, API access)
- Environment setup
- API token configuration
- Initial setup commands
- Verification steps

### docs/user-guide.md
- How to create a new spec
- Template selection guide
- Frontmatter field reference
- Cross-referencing guide
- Validation workflow
- Confluence sync process

### docs/developer-guide.md
- Code architecture
- How to modify templates
- How to extend validation
- How to add new markdown conversions
- API documentation
- Testing guide

### docs/api-configuration.md
- Confluence API setup
- Jira API setup (future)
- Microsoft Graph API setup
- Service account creation
- Permission requirements
- Troubleshooting API issues

### docs/troubleshooting.md
- Common validation errors
- Confluence sync issues
- Link resolution problems
- API authentication failures
- Performance issues

## Code Quality Standards

1. **Python Code**
   - Follow PEP 8
   - Type hints for all functions
   - Docstrings for all public functions/classes
   - Error handling with specific exceptions
   - Logging at appropriate levels

2. **Markdown Templates**
   - Clear section headers
   - Instructional comments where helpful
   - Example content showing expected format
   - Validation-friendly structure

3. **Configuration**
   - YAML for configs
   - Comments explaining each setting
   - Example values
   - Security notes (never commit tokens)

## Dependencies (requirements.txt)

```
# Core
python-frontmatter>=1.0.0
PyYAML>=6.0
requests>=2.31.0

# Markdown processing
markdown>=3.4.0
beautifulsoup4>=4.12.0

# Office document processing (Phase 2)
python-pptx>=0.6.21
openpyxl>=3.1.2

# Microsoft integration (Phase 2)
msal>=1.24.0
msgraph-core>=0.2.2

# Development
pytest>=7.4.0
pytest-cov>=4.1.0
black>=23.7.0
flake8>=6.1.0
```

## Success Criteria

You're done when:
- [ ] All directory structure exists
- [ ] All templates are comprehensive and usable
- [ ] Example documents pass validation
- [ ] Validation script catches all specified errors
- [ ] Conversion script handles all markdown features
- [ ] GitHub Actions workflows run successfully
- [ ] All documentation is complete and clear
- [ ] Code has proper error handling and logging
- [ ] README provides clear getting started path

## Build Order

Follow this sequence:

1. Create directory structure and .gitignore
2. Create requirements.txt
3. Create comprehensive templates with examples
4. Build validation script with tests
5. Create GitHub Actions for validation
6. Build Confluence API wrapper
7. Build markdown converter
8. Build main conversion script with dry-run
9. Create Confluence sync GitHub Action
10. Write all documentation
11. Create Microsoft integration (optional)
12. Final testing and polish

## Important Notes

- **Security**: Never commit API tokens. Use environment variables or GitHub secrets.
- **Idempotency**: All sync operations should be safe to run multiple times.
- **Error Recovery**: Scripts should not leave partial state on error.
- **Logging**: Use structured logging for debugging.
- **Progress**: Show progress indicators for long operations.
- **Configuration**: Externalize all configuration (no hardcoded values).

## Questions to Resolve Before Building

If you encounter ambiguity, make reasonable decisions and document them. Specifically:

1. Should validation be blocking (prevent commits) or just warning?
2. How should we handle merge conflicts in Confluence?
3. Should we preserve Confluence page history or overwrite?
4. How to handle deleted files (delete from Confluence or just orphan)?
5. What to do if cross-reference target doesn't exist yet?

Default answers: (1) Blocking in CI, (2) Last write wins, (3) Preserve history, (4) Leave orphaned, (5) Create placeholder link and warn.

Now build this system step by step, creating production-quality code with proper error handling, logging, and documentation. Start with Phase 1 (Foundation and Validation), then move to Phase 2 (Confluence Conversion), then optionally Phase 3 (Microsoft Integration).
