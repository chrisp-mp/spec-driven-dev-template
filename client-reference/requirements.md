# Project Documentation System - Requirements

## Project Overview

Build a comprehensive documentation system for AI-first software development projects that supports:
- Spec-driven development workflows
- Git-native version control
- Future migration to Jira/Confluence
- Integration with Microsoft 365 stack (SharePoint, Teams, Power BI)
- Automated governance reporting for traditional consultancies

## Target Users

1. **Engineering Team** - AI-first developers using Claude Code/Codex
2. **Project Managers** - Need visibility into progress and metrics
3. **External Consultancy** - Traditional governance with Excel/PowerPoint reports
4. **Stakeholders** - Need high-level status and dashboards

## Core Requirements

### 1. Documentation Structure

**Must Have:**
- Hierarchical folder structure mirroring future Confluence spaces
- Markdown-based documents with YAML frontmatter for metadata
- Template system for consistency (feature specs, ADRs, requirements, patterns)
- Support for both requirements and technical specifications
- Cross-document linking that will migrate to Confluence

**Metadata Requirements:**
- Confluence space/parent page mapping
- Jira issue linking (project, epic, issue type, custom fields)
- Document status tracking (draft, in-review, approved, implemented)
- Versioning information
- Author and reviewer tracking
- Related documents references
- Consultancy mappings (deliverables, work packages, budget)

### 2. Template System

**Required Templates:**

1. **Feature Specification Template**
   - Business context (user stories, success metrics)
   - Technical specification (API contracts, data models, frontend components)
   - Security requirements
   - Performance requirements
   - AI build instructions (reference implementations, step-by-step process)
   - Testing requirements with checklists
   - Review checklist
   - Deployment notes

2. **Architecture Decision Record (ADR) Template**
   - Context and problem statement
   - Decision drivers
   - Considered options with pros/cons
   - Decision outcome
   - Implementation notes

3. **Business Requirements Template**
   - Problem statement
   - User personas
   - Use cases
   - Acceptance criteria
   - Success metrics
   - Constraints and assumptions

4. **Technical Pattern Template**
   - Pattern name and purpose
   - When to use / when not to use
   - Code examples
   - Common pitfalls
   - References to implementations

### 3. Validation System

**Must Have:**
- Python script to validate all markdown documents
- Check for required frontmatter fields
- Validate YAML syntax
- Check for broken internal links
- Verify Confluence-incompatible markdown (mermaid, complex tables)
- Report missing metadata
- Pre-commit hook integration
- CI/CD integration for automated validation

**Validation Rules:**
- All documents must have title and confluence metadata
- Status field must be valid enum
- Dates must be ISO 8601 format
- Cross-references must point to existing files
- No prohibited markdown features for Confluence

### 4. Confluence Migration System

**Must Have:**
- Python script to convert Markdown to Confluence storage format
- Support for:
  - Headers (h1-h6)
  - Bold, italic, code
  - Code blocks with syntax highlighting
  - Tables
  - Lists (ordered, unordered, nested)
  - Links (external and internal cross-references)
  - Images
  - Callouts/admonitions (info, warning, tip boxes)
- Two-pass import:
  - Pass 1: Create all pages
  - Pass 2: Fix cross-references with correct page IDs
- Confluence REST API integration
- Create/update pages with version management
- Add labels from frontmatter
- Set page hierarchy (parent/child relationships)
- Handle authentication (username + API token)

**Nice to Have:**
- Dry-run mode to preview changes
- Selective sync (only changed files)
- Rollback capability
- Conflict detection

### 5. GitHub Integration

**Must Have:**
- GitHub Actions workflow for:
  - Validation on PR
  - Auto-sync to Confluence on merge to main
  - Notification to Teams/Slack on sync
- Issue templates that map to spec templates
- PR template with spec checklist
- GitHub webhook receiver for real-time updates

**Metadata in Issues:**
- Consultancy deliverable mapping
- Work package assignment
- Estimated vs actual complexity
- Start/end dates
- Status and RAG indicators

### 6. Microsoft 365 Integration (Phase 2)

**SharePoint Lists Structure:**
- Feature Tracker (ID, name, status, complexity, deliverable, hours, RAG)
- Sprint Summary (sprint name, dates, velocity, features completed)
- RAID Log (type, description, impact, mitigation, owner, status)
- Budget Tracking (work package, deliverable, budget vs actual hours)

**Automation:**
- Azure Function or Power Automate to sync GitHub → SharePoint
- Scheduled report generation (weekly PowerPoint and Excel)
- Teams notifications for key events
- Power BI dashboard with live data

**Reports:**
- Weekly status report (PowerPoint) - auto-generated from template
- Budget tracker (Excel) - auto-populated with formulas
- Feature list (Excel) - with RAG status formatting
- RAID log (Excel) - sorted by priority

### 7. Directory Structure

```
/project-docs
├── .confluence/
│   └── config.yml                    # Confluence space mappings
├── .github/
│   └── workflows/
│       ├── validate-docs.yml
│       └── confluence-sync.yml
├── scripts/
│   ├── validate_docs.py
│   ├── convert_to_confluence.py
│   └── sync_github_sharepoint.py
├── templates/
│   ├── feature-spec-template.md
│   ├── adr-template.md
│   ├── requirement-template.md
│   ├── technical-pattern-template.md
│   └── ppt/
│       └── Weekly_Status_Report_Template.pptx
├── requirements/
│   ├── _space.yml
│   ├── README.md
│   ├── business-requirements/
│   └── functional-requirements/
└── specifications/
    ├── _space.yml
    ├── README.md
    ├── architecture/
    │   └── adrs/
    ├── features/
    └── technical-patterns/
```

## Technical Constraints

### Technology Stack

**Documentation:**
- Markdown with YAML frontmatter
- Python 3.10+ for scripts
- Requests library for API calls
- PyYAML for metadata parsing
- python-frontmatter for document parsing

**CI/CD:**
- GitHub Actions
- Pre-commit hooks (optional)

**APIs:**
- Confluence REST API v2
- Jira REST API (future)
- Microsoft Graph API (Phase 2)

**Microsoft Integration:**
- SharePoint Online
- Azure Functions or Power Automate
- Power BI
- Microsoft Teams

### Security & Permissions

- API tokens stored as GitHub secrets
- Service accounts for automation
- Read-only access to Confluence for external consultancy
- Audit trail for all document changes (via Git)
- Separate SharePoint permissions for internal vs external users

## Success Criteria

### Phase 1: Core System (Weeks 1-2)
- [ ] Directory structure created
- [ ] All templates implemented
- [ ] Validation script working
- [ ] Can create sample specs using templates
- [ ] Pre-commit hook prevents invalid commits
- [ ] GitHub Actions validate on PR

### Phase 2: Confluence Migration (Week 3)
- [ ] Conversion script handles all markdown features
- [ ] Can create/update pages via API
- [ ] Cross-references resolve correctly
- [ ] Labels applied from frontmatter
- [ ] Page hierarchy maintained
- [ ] Automated sync on merge to main

### Phase 3: Microsoft Integration (Week 4)
- [ ] SharePoint lists created
- [ ] GitHub webhook → SharePoint sync working
- [ ] Report generation scripts functional
- [ ] PowerPoint reports auto-generated
- [ ] Excel reports auto-populated
- [ ] Teams notifications sent
- [ ] Power BI dashboard displays live data

## Non-Functional Requirements

### Performance
- Validation should run in < 30 seconds for 100 documents
- Confluence sync should handle 50 documents in < 5 minutes
- Report generation should complete in < 2 minutes

### Usability
- Engineers can create new specs in < 10 minutes using templates
- Documentation viewable in any markdown editor
- Search works across all documents (grep/IDE search)
- Clear error messages from validation

### Maintainability
- Code follows PEP 8 (Python)
- Scripts have error handling and logging
- Configuration externalized (YAML files)
- README with setup and usage instructions

### Reliability
- Validation catches 95%+ of common errors
- Confluence sync is idempotent (safe to re-run)
- Failed syncs don't leave partial state
- Rollback capability for migrations

## Future Enhancements (Out of Scope for MVP)

- Real-time collaboration (Confluence handles this)
- Document approval workflows (Confluence handles this)
- Automated diagram generation
- Integration with other tools (Linear, Asana, etc.)
- Multi-language support
- PDF export
- Search indexing
- Analytics on documentation usage

## Acceptance Criteria

The system is complete when:

1. A new engineer can create a feature spec from template in 10 minutes
2. The spec passes validation automatically
3. The spec can be committed to Git and reviewed via PR
4. On merge, the spec automatically syncs to Confluence
5. Consultancy can view the spec in Confluence with proper formatting
6. SharePoint lists are updated with feature metadata
7. Weekly reports are auto-generated and accessible to consultancy
8. All cross-references between documents work correctly
9. The system includes comprehensive documentation for setup and usage

## Documentation Requirements

Provide:
- README.md with setup instructions
- User guide for creating new specs
- Developer guide for modifying scripts
- API configuration guide (Confluence, SharePoint)
- Troubleshooting guide
- Examples of each template filled out

## Timeline

- **Week 1**: Core structure, templates, validation
- **Week 2**: Confluence conversion and sync
- **Week 3**: Testing and refinement
- **Week 4**: Microsoft integration (optional)

## Dependencies

- GitHub repository access
- Confluence Cloud instance (for testing migration)
- Microsoft 365 tenant (for Phase 2)
- Azure subscription (for Azure Functions, optional)
