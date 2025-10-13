# HSBC Client Portal - Documentation System

A comprehensive, git-native documentation system for AI-first software development that seamlessly migrates to Confluence and integrates with traditional governance reporting.

> 📚 **[View Complete Documentation Index](DOCUMENTATION_INDEX.md)** - Quick access to all specifications and requirements

## Overview

This repository contains all requirements, specifications, and architecture documentation for the HSBC Client Portal MVP. The documentation system is designed to:

- ✅ Support spec-driven, AI-first development workflows
- ✅ Version control all documentation in Git with markdown
- ✅ Automatically sync to Confluence when ready
- ✅ Integrate with Jira for issue tracking
- ✅ Generate governance reports for traditional consultancies (Excel, PowerPoint)
- ✅ Provide comprehensive metadata for traceability

## Quick Start

### For Engineers

```bash
# 1. Clone the repository
git clone <repository-url>
cd shk-hsbc-portal

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create a new feature spec from template
cp templates/feature-spec-template.md specifications/features/my-new-feature.md

# 4. Edit the spec, fill in all sections
# (Use Claude Code, Cursor, or your favorite editor)

# 5. Validate your spec
python scripts/validate_docs.py --files specifications/features/my-new-feature.md

# 6. Commit and create PR
git add specifications/features/my-new-feature.md
git commit -m "Add feature spec for X"
git push origin feature/my-new-feature
```

The PR will automatically:
- Validate all markdown documents
- Check for broken links
- Verify metadata completeness

On merge to main:
- Documentation automatically syncs to Confluence
- Jira issues can be created (optional)
- Team notification sent

### For Product Managers

1. **Browse Documentation:**
   - 📚 **[Documentation Index](DOCUMENTATION_INDEX.md)** - Complete index with links to all specs
   - [Requirements](requirements/) - Business and functional requirements
   - [Specifications](specifications/) - Technical specifications
   - [Examples](examples/) - Example documents

2. **Create New Requirement:**
   ```bash
   cp templates/requirement-template.md requirements/business-requirements/my-requirement.md
   # Edit the file, validate, and commit
   ```

3. **Track Progress:**
   - Document status tracked in frontmatter (draft, in-review, approved, implemented)
   - View in Confluence after sync
   - Link to Jira for issue tracking

### For Stakeholders

- **View in GitHub:** Browse markdown files directly
  - 📚 Start with [Documentation Index](DOCUMENTATION_INDEX.md) for overview
- **View in Confluence:** After sync, all docs available in Confluence spaces
- **Reports:** Automated Excel and PowerPoint reports generated weekly

## Project Structure

```
shk-hsbc-portal/
├── .confluence/
│   └── config.yml                    # Confluence and integration configuration
├── .github/
│   └── workflows/
│       ├── validate-docs.yml         # PR validation
│       └── confluence-sync.yml       # Auto-sync on merge
├── scripts/
│   ├── validate_docs.py              # Document validation
│   ├── convert_to_confluence.py      # Confluence sync
│   └── utils/                        # Helper modules
├── templates/
│   ├── feature-spec-template.md      # Feature specification template
│   ├── adr-template.md               # Architecture decision template
│   ├── requirement-template.md       # Business requirement template
│   └── technical-pattern-template.md # Technical pattern template
├── requirements/
│   ├── README.md                     # Requirements space homepage
│   ├── business-requirements/        # Business requirements
│   └── functional-requirements/      # Functional requirements
├── specifications/
│   ├── README.md                     # Specifications space homepage
│   ├── architecture/                 # Architecture docs
│   │   └── adrs/                     # Architecture Decision Records
│   ├── features/                     # Feature specifications
│   └── technical-patterns/           # Reusable patterns
├── examples/                         # Example documents
├── docs/                             # System documentation
├── requirements.txt                  # Python dependencies
└── README.md                         # This file
```

## Documentation Types

### Business Requirements

High-level business needs, user personas, use cases.

**Template:** [requirement-template.md](templates/requirement-template.md)
**Example:** [Unified Client Portal](examples/requirement-example.md)

**Key Sections:**
- Problem statement and desired outcome
- User personas and use cases
- Functional and non-functional requirements
- Success metrics and KPIs
- Constraints and assumptions

### Feature Specifications

Detailed technical specifications for features.

**Template:** [feature-spec-template.md](templates/feature-spec-template.md)
**Example:** [Client Document Inventory](examples/feature-spec-example.md)

**Key Sections:**
- Business context and user stories
- Technical architecture and data models
- API contracts and endpoints
- Security and performance requirements
- AI build instructions (for Claude Code, Copilot)
- Testing and deployment guidance

### Architecture Decision Records (ADRs)

Document significant technical decisions.

**Template:** [adr-template.md](templates/adr-template.md)
**Example:** [ADR-001: GCP Selection](examples/adr-example.md)

**Key Sections:**
- Context and problem statement
- Options considered with pros/cons
- Decision and rationale
- Consequences and trade-offs
- Implementation notes

### Technical Patterns

Reusable implementation patterns and code examples.

**Template:** [technical-pattern-template.md](templates/technical-pattern-template.md)

**Key Sections:**
- Pattern intent and purpose
- When to use / when not to use
- Code examples (Python, TypeScript)
- Testing strategy
- Common pitfalls

## Workflow

### Creating New Documentation

1. **Choose the right template** based on document type
2. **Copy template** to appropriate directory
3. **Fill in all sections** - Don't skip required fields
4. **Add metadata** - Confluence space, Jira project, status, etc.
5. **Link related docs** - Cross-reference other documents
6. **Validate** - Run validation script
7. **Create PR** - Submit for review
8. **Merge** - Auto-syncs to Confluence

### Document Lifecycle

```
draft → in-review → approved → implemented
```

Update the `status` field in frontmatter as document progresses.

### Validation

All documents are validated on PR:

```bash
# Validate all documents
python scripts/validate_docs.py

# Validate specific files
python scripts/validate_docs.py --files path/to/doc.md

# Verbose output
python scripts/validate_docs.py --verbose

# Auto-fix common issues
python scripts/validate_docs.py --fix
```

**Validation Checks:**
- Required frontmatter fields present
- Valid YAML syntax
- Status is valid enum
- Cross-references point to existing files
- No Confluence-incompatible markdown features
- Proper date formats

### Confluence Sync

Documentation syncs to Confluence automatically on merge to main:

```bash
# Manual sync (dry-run)
python scripts/convert_to_confluence.py --dry-run

# Manual sync (for real)
python scripts/convert_to_confluence.py

# Sync specific files
python scripts/convert_to_confluence.py --files path/to/doc.md

# Force update even if unchanged
python scripts/convert_to_confluence.py --force
```

**Sync Process:**
1. Converts markdown to Confluence storage format
2. Creates or updates pages in Confluence
3. Sets page hierarchy (parent/child relationships)
4. Applies labels from frontmatter
5. Fixes cross-references to Confluence page links
6. Preserves page history

## Frontmatter Metadata

All documents require YAML frontmatter:

```yaml
---
# Confluence Configuration
confluence:
  space: HSBCSPEC              # Space key
  parent: Features             # Parent page title
  labels: [feature, mvp]       # Page labels

# Jira Configuration (optional)
jira:
  project: HSBC                # Project key
  issue_type: Epic             # Issue type
  components: [Backend]        # Components
  labels: [feature]            # Labels

# Document Metadata
title: "Feature: My Feature"
status: draft                  # draft, in-review, approved, implemented
version: 1.0
author: Your Name
created: 2025-10-07
last_updated: 2025-10-07
reviewers: [Reviewer1, Reviewer2]
related_docs:
  - path/to/related-doc.md
---
```

## AI-First Development

This documentation system is optimized for AI assistants like Claude Code:

### AI Build Instructions

Every feature spec includes an **AI Build Instructions** section with:
- Reference implementations
- Step-by-step build process
- Code style and patterns
- Common pitfalls to avoid

### Using with Claude Code

```bash
# Claude can read the spec and implement it
claude code "Implement the feature specified in specifications/features/document-inventory.md"

# Claude can validate against acceptance criteria
claude code "Test the document upload feature and verify all acceptance criteria"

# Claude can update documentation
claude code "Update the ADR for database selection with our final decision"
```

### Using with GitHub Copilot

Open a feature spec in your editor and Copilot will:
- Suggest implementations based on the spec
- Generate tests from acceptance criteria
- Propose API endpoints from contracts
- Create data models from entity definitions

## Configuration

### Confluence Setup

Edit `.confluence/config.yml`:

```yaml
confluence:
  url: "https://your-company.atlassian.net/wiki"
  # Set environment variables:
  # CONFLUENCE_USERNAME
  # CONFLUENCE_API_TOKEN
```

Generate API token: https://id.atlassian.com/manage-profile/security/api-tokens

### Environment Variables

```bash
# Required for Confluence sync
export CONFLUENCE_USERNAME="your-email@company.com"
export CONFLUENCE_API_TOKEN="your-api-token"

# Optional: Microsoft 365 integration
export MICROSOFT_CLIENT_SECRET="your-secret"
```

## Documentation Standards

### Markdown Style

- Use ATX-style headers (`# Header`)
- Use fenced code blocks with language specification
- Use tables for structured data
- Use task lists for checklists
- Avoid HTML (not Confluence-compatible)

### Writing Guidelines

- **Be specific:** "< 2 seconds" not "fast"
- **Be testable:** Define clear acceptance criteria
- **Be complete:** Fill in all template sections
- **Be consistent:** Follow existing examples
- **Link generously:** Cross-reference related docs

### Code Examples

- Provide both Python and TypeScript examples
- Include complete, runnable code
- Add comments explaining non-obvious parts
- Show error handling
- Include tests

## Development Workflow

### For Feature Development

1. **Read the feature spec** completely
2. **Understand the context** - Review linked requirements and ADRs
3. **Follow AI build instructions** - Step-by-step implementation guide
4. **Implement** - Write code following patterns
5. **Test** - Validate against acceptance criteria
6. **Update docs** - Keep spec current with implementation

### For Documentation Updates

1. **Create feature branch** - `doc/update-feature-spec`
2. **Make changes** - Edit markdown files
3. **Validate** - Run validation script
4. **Commit and push** - Create PR
5. **Review** - Get stakeholder approval
6. **Merge** - Auto-syncs to Confluence

## Troubleshooting

### Validation Errors

**Error:** "Missing required field: title"
**Fix:** Add `title: "Document Title"` to frontmatter

**Error:** "Invalid status value"
**Fix:** Use one of: draft, in-review, approved, implemented, deprecated

**Error:** "Broken link to path/to/doc.md"
**Fix:** Verify the file exists and path is correct

### Sync Issues

**Issue:** "Page not found in Confluence"
**Fix:** Ensure parent page exists, check space key

**Issue:** "Permission denied"
**Fix:** Verify API token has write access to space

**Issue:** "Invalid Confluence storage format"
**Fix:** Check for unsupported markdown features (mermaid, math)

## Additional Resources

- [Setup Guide](docs/setup-guide.md) - Detailed setup instructions
- [User Guide](docs/user-guide.md) - Creating and managing specs
- [Developer Guide](docs/developer-guide.md) - Extending the system
- [API Configuration](docs/api-configuration.md) - API setup details

## Support

- **Issues:** [GitHub Issues](link-to-issues)
- **Questions:** [Slack #project-docs](link)
- **Documentation:** [docs/](docs/)

## License

[Your License]

---

## Project Status

**Phase 1: Foundation** ✅ Complete
- ✅ Directory structure created
- ✅ Templates implemented (4 comprehensive templates)
- ✅ Example documents created (3 complete examples)
- ✅ Configuration files ready
- ✅ 7 comprehensive specifications created (5,496 lines)

**Phase 2: Validation** ✅ Complete
- ✅ Validation utility modules (config_loader, markdown_parser, validators)
- ✅ Main validation script (validate_docs.py) with CLI interface
- ✅ Pre-commit hooks (.pre-commit-config.yaml)
- ✅ GitHub Actions workflow (validate-docs.yml)
- ✅ Tested and working on 19 documents

**Phase 3: Confluence Sync** 📋 Next
- ⏳ Markdown to Confluence HTML converter
- ⏳ Confluence API wrapper
- ⏳ Sync automation with dry-run mode
- ⏳ Cross-reference resolution

**Phase 4: Microsoft Integration** 📋 Planned
- ⏳ SharePoint sync
- ⏳ Report generation (Excel, PowerPoint)
- ⏳ Teams notifications

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run validation
5. Submit a pull request

## Authors

- **Technical Team** - Prive + Synthesis
- **Product Team** - HSBC Asset Management

## Acknowledgments

- Inspired by AI-first development practices
- Built for modern, cloud-native architectures
- Designed for seamless Confluence integration
