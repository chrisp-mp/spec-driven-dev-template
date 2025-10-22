---
name: Documentation Generator
description: Creates new documentation from templates including BRDs, feature specs, ADRs, requirements, and technical patterns. Use this skill when the user asks to create a new document, spec, requirement, BRD, ADR, or wants to start documenting a feature or requirement.
allowed-tools: Read, Write, Glob
---

# Documentation Generator Skill

This skill helps create new documentation from templates, ensuring consistent structure and required metadata across all project documentation.

## When to Use This Skill

Use this skill when:
- User asks to "create a new spec" or "create a BRD"
- Starting documentation for a new feature
- Writing a new business requirement
- Documenting an architecture decision (ADR)
- Creating a technical pattern document
- User needs a template for documentation
- Setting up a new project's documentation

## What This Skill Does

The documentation generator:

1. **Provides Template Selection**
   - Lists available templates
   - Explains when to use each template
   - Helps user choose the right template

2. **Creates Documents from Templates**
   - Copies template to appropriate location
   - Sets up initial frontmatter
   - Includes helpful comments and examples
   - Ensures proper file naming

3. **Pre-fills Metadata**
   - Sets current date
   - Adds author information
   - Configures Confluence space mapping
   - Sets initial status to "draft"

4. **Guides Content Creation**
   - Shows required sections
   - Provides inline instructions
   - Includes examples for each section
   - Links to related documentation

5. **Validates Structure**
   - Ensures all required sections present
   - Checks frontmatter is valid
   - Verifies file location is correct

## Available Templates

### 1. Business Requirements Document (BRD)

**Template**: `templates/requirement-template.md`

**Use When**:
- Documenting high-level business needs
- Defining user personas and use cases
- Capturing stakeholder requirements
- Starting a new project or initiative

**Key Sections**:
- Problem statement and desired outcome
- User personas and use cases
- Functional and non-functional requirements
- Success metrics and KPIs
- Constraints and assumptions

**Example Output Location**: `requirements/business-requirements/unified-client-portal.md`

### 2. Feature Specification

**Template**: `templates/feature-spec-template.md`

**Use When**:
- Designing a specific feature for development
- Need detailed technical specifications
- Planning implementation with AI assistants
- Creating developer-ready documentation

**Key Sections**:
- Business context and user stories
- Technical architecture and data models
- API contracts and endpoints
- Security and performance requirements
- AI build instructions
- Testing and deployment guidance

**Example Output Location**: `specifications/features/task-management.md`

### 3. Architecture Decision Record (ADR)

**Template**: `templates/adr-template.md`

**Use When**:
- Making significant technical decisions
- Evaluating technology choices
- Documenting architectural patterns
- Recording trade-off analysis

**Key Sections**:
- Context and problem statement
- Options considered with pros/cons
- Decision and rationale
- Consequences and trade-offs
- Implementation notes

**Example Output Location**: `specifications/architecture/adrs/001-database-selection.md`

### 4. Technical Pattern

**Template**: `templates/technical-pattern-template.md`

**Use When**:
- Documenting reusable implementation patterns
- Creating coding guidelines
- Sharing best practices
- Establishing team standards

**Key Sections**:
- Pattern intent and purpose
- When to use / when not to use
- Code examples (Python, TypeScript)
- Testing strategy
- Common pitfalls

**Example Output Location**: `specifications/technical-patterns/error-handling.md`

## Usage Examples

### Example 1: Create a New BRD

```bash
# User asks: "I need to create a BRD for a new reporting dashboard"

# Step 1: Copy template
cp templates/requirement-template.md requirements/business-requirements/reporting-dashboard.md

# Step 2: User edits the file to fill in all sections

# Step 3: Validate
python scripts/validate_docs.py --files requirements/business-requirements/reporting-dashboard.md
```

### Example 2: Create a Feature Spec

```bash
# User asks: "Create a feature spec for user authentication"

# Step 1: Copy template
cp templates/feature-spec-template.md specifications/features/user-authentication.md

# Step 2: User fills in the spec

# Step 3: Validate
python scripts/validate_docs.py --files specifications/features/user-authentication.md
```

### Example 3: Create an ADR

```bash
# User asks: "Document our decision to use PostgreSQL"

# Step 1: Find next ADR number
ls specifications/architecture/adrs/
# If last is 003-*, next is 004-*

# Step 2: Copy template
cp templates/adr-template.md specifications/architecture/adrs/004-postgresql-selection.md

# Step 3: User fills in the ADR

# Step 4: Validate
python scripts/validate_docs.py --files specifications/architecture/adrs/004-postgresql-selection.md
```

### Example 4: Create a Technical Pattern

```bash
# User asks: "Document our API error handling pattern"

# Step 1: Copy template
cp templates/technical-pattern-template.md specifications/technical-patterns/api-error-handling.md

# Step 2: User fills in the pattern with code examples

# Step 3: Validate
python scripts/validate_docs.py --files specifications/technical-patterns/api-error-handling.md
```

## Instructions for Claude

When the user asks to create new documentation, follow these steps:

1. **Determine Document Type**
   Ask clarifying questions:
   - "What type of document do you need? (BRD, feature spec, ADR, technical pattern)"
   - "What is the subject/feature being documented?"
   - "Is this for requirements or specifications?"

2. **Choose Template**
   Based on user's needs:
   - Business need → `requirement-template.md`
   - Feature design → `feature-spec-template.md`
   - Architecture decision → `adr-template.md`
   - Code pattern → `technical-pattern-template.md`

3. **Determine File Location**
   Follow naming conventions:
   - BRDs: `requirements/business-requirements/{kebab-case-name}.md`
   - Functional Requirements: `requirements/functional-requirements/{kebab-case-name}.md`
   - Feature Specs: `specifications/features/{kebab-case-name}.md`
   - ADRs: `specifications/architecture/adrs/{number}-{kebab-case-name}.md`
   - Patterns: `specifications/technical-patterns/{kebab-case-name}.md`

4. **Create Document from Template**
   ```bash
   # Read the template
   cat templates/{template-name}.md

   # Copy to destination
   cp templates/{template-name}.md {destination-path}
   ```

5. **Customize Initial Content**
   Update the frontmatter with:
   ```yaml
   ---
   title: "{User-Provided Title}"
   status: draft
   author: "{User Name}"
   created: {current-date}
   last_updated: {current-date}
   confluence:
     space: SD  # or appropriate space
     parent: "{Appropriate Parent}"
     labels: [draft]
   ---
   ```

6. **Guide User Through Sections**
   - Point out required sections
   - Provide examples from existing docs
   - Link to similar documents for reference
   - Explain what should go in each section

7. **Validate the Document**
   ```bash
   python scripts/validate_docs.py --files {path-to-new-doc}
   ```

8. **Offer Next Steps**
   - "Would you like me to help fill in any sections?"
   - "Shall I create a related Jira issue?"
   - "Ready to commit this to git?"

## File Naming Conventions

### Use Kebab-Case
```
✓ user-authentication.md
✓ reporting-dashboard.md
✓ api-error-handling.md

✗ UserAuthentication.md
✗ reporting_dashboard.md
✗ Api Error Handling.md
```

### ADRs Use Numbers
```
✓ 001-database-selection.md
✓ 002-authentication-strategy.md
✓ 003-cloud-provider.md

✗ database-selection.md (missing number)
✗ ADR-1-database-selection.md (wrong format)
```

### Be Descriptive
```
✓ client-document-inventory-feature.md
✓ unified-client-portal-requirements.md

✗ feature1.md (not descriptive)
✗ requirements.md (too generic)
```

## Frontmatter Templates

### For Business Requirements

```yaml
---
confluence:
  space: SD
  parent: "HSBC Portal - Requirements"
  labels: [requirement, business, mvp]

jira:
  project: SCRUM
  issue_type: Epic
  labels: [requirement]

title: "Requirement: {Title}"
status: draft
version: 1.0
author: {Author Name}
created: {YYYY-MM-DD}
last_updated: {YYYY-MM-DD}
reviewers: []
related_docs: []
---
```

### For Feature Specifications

```yaml
---
confluence:
  space: SD
  parent: "HSBC Portal - Specifications"
  labels: [feature-spec, mvp]

jira:
  project: SCRUM
  issue_type: Story
  components: [Backend, Frontend]
  labels: [feature]

title: "Feature: {Title}"
status: draft
version: 1.0
author: {Author Name}
created: {YYYY-MM-DD}
last_updated: {YYYY-MM-DD}
reviewers: []
related_docs: []
---
```

### For ADRs

```yaml
---
confluence:
  space: SD
  parent: "Architecture Decisions"
  labels: [adr, architecture]

title: "ADR-{NNN}: {Decision Title}"
status: approved
version: 1.0
author: {Author Name}
created: {YYYY-MM-DD}
last_updated: {YYYY-MM-DD}
reviewers: []
related_docs: []
---
```

## Directory Structure Reference

```
shk-hsbc-portal/
├── requirements/
│   ├── README.md                      # Space homepage
│   ├── _space.yml                     # Space configuration
│   ├── business-requirements/
│   │   ├── _page.yml                  # Parent page config
│   │   └── {requirement-name}.md      # Individual requirements
│   └── functional-requirements/
│       ├── _page.yml
│       └── {requirement-name}.md
├── specifications/
│   ├── README.md                      # Space homepage
│   ├── _space.yml                     # Space configuration
│   ├── architecture/
│   │   ├── _page.yml
│   │   ├── system-overview.md
│   │   └── adrs/
│   │       ├── _page.yml
│   │       └── {NNN-decision-name}.md # Numbered ADRs
│   ├── features/
│   │   ├── _page.yml
│   │   └── {feature-name}.md          # Individual features
│   └── technical-patterns/
│       ├── _page.yml
│       └── {pattern-name}.md          # Reusable patterns
└── templates/
    ├── requirement-template.md
    ├── feature-spec-template.md
    ├── adr-template.md
    └── technical-pattern-template.md
```

## Template Contents Overview

### requirement-template.md
- Problem Statement
- Desired Outcome
- User Personas
- Use Cases
- Functional Requirements
- Non-Functional Requirements
- Success Metrics
- Constraints and Assumptions
- Dependencies

### feature-spec-template.md
- Business Context
- User Stories
- Requirements Summary
- Technical Architecture
- Data Models
- API Contracts
- Security Requirements
- Performance Requirements
- AI Build Instructions
- Testing Strategy
- Deployment Guide
- Acceptance Criteria

### adr-template.md
- Context
- Problem Statement
- Options Considered
- Decision
- Rationale
- Consequences
- Pros and Cons
- Implementation Notes
- References

### technical-pattern-template.md
- Pattern Intent
- Problem
- Solution
- When to Use
- When Not to Use
- Implementation (with code)
- Testing Strategy
- Common Pitfalls
- Examples
- Related Patterns

## Best Practices

1. **Always Start with Templates**
   - Don't create blank documents
   - Templates ensure consistency
   - All required sections included

2. **Fill in Frontmatter Completely**
   - Required fields must be present
   - Use correct date format (YYYY-MM-DD)
   - Set appropriate Confluence space
   - Choose valid status value

3. **Use Descriptive Titles**
   - Prefix with document type: "Feature:", "ADR-NNN:", "Requirement:"
   - Be specific and clear
   - Avoid abbreviations unless standard

4. **Link Related Documents**
   - Reference related requirements
   - Link to ADRs for decisions
   - Cross-reference features
   - Build documentation graph

5. **Validate Before Committing**
   - Run validation script
   - Fix all errors
   - Address warnings
   - Ensure all sections complete

6. **Update Status as You Progress**
   - draft → in-review → approved → implemented
   - Keep status current
   - Reflects document lifecycle

## Common Issues and Solutions

### Issue: Don't Know Which Template to Use

**Solution**: Use this decision tree:
- Describing business need? → BRD (requirement-template)
- Designing feature for development? → Feature Spec
- Making architectural choice? → ADR
- Documenting code pattern? → Technical Pattern

### Issue: Not Sure Where to Put the File

**Solution**: Follow these rules:
- Business requirements → `requirements/business-requirements/`
- Functional requirements → `requirements/functional-requirements/`
- Feature designs → `specifications/features/`
- Architecture decisions → `specifications/architecture/adrs/`
- Code patterns → `specifications/technical-patterns/`

### Issue: Frontmatter is Invalid

**Solution**:
- Check YAML syntax (indentation with spaces)
- Required fields: title, status, confluence
- Valid status: draft, in-review, approved, implemented, deprecated
- Dates in YYYY-MM-DD format

### Issue: Validation Fails on New Document

**Solution**:
- Ensure all required fields present
- Fill in at least section headers (can be empty content)
- Remove placeholder text from template
- Check cross-references are valid

## Integration with Validation

After creating a document, always validate:

```bash
# Validate the new document
python scripts/validate_docs.py --files {path-to-new-doc}

# If errors found, fix them
# Then validate again

# Once validation passes, commit
git add {path-to-new-doc}
git commit -m "Add {document-type} for {feature-name}"
```

## Integration with Confluence Sync

After validation passes, document can be synced:

```bash
# Dry-run to see what would happen
python scripts/convert_to_confluence.py --files {path-to-new-doc} --dry-run

# If dry-run looks good, sync for real
python scripts/convert_to_confluence.py --files {path-to-new-doc}
```

## Related Skills

- **validate-docs**: Validates created documentation
- **confluence-sync**: Syncs documentation to Confluence

## Resources

- Templates: `templates/`
- Examples: `examples/`
- User Guide: `docs/user-guide.md`
- Validation Config: `.confluence/config.yml`

## Quick Reference

| Document Type | Template | Output Location | Numbering |
|--------------|----------|----------------|-----------|
| Business Requirement | requirement-template.md | requirements/business-requirements/ | No |
| Functional Requirement | requirement-template.md | requirements/functional-requirements/ | No |
| Feature Spec | feature-spec-template.md | specifications/features/ | No |
| ADR | adr-template.md | specifications/architecture/adrs/ | Yes (NNN-) |
| Technical Pattern | technical-pattern-template.md | specifications/technical-patterns/ | No |
