# Requirements

This space contains all business and functional requirements for the project.

## Organization

### Business Requirements
High-level business needs, objectives, and strategic requirements.

**Location**: `business-requirements/`

Documents in this section should answer:
- What business problem are we solving?
- Who are the users and what are their needs?
- What are the expected business outcomes?
- What are the success metrics?

### Functional Requirements
Detailed functional requirements derived from business needs.

**Location**: `functional-requirements/`

Documents in this section should answer:
- What must the system do?
- What are the specific capabilities required?
- What are the user workflows and interactions?
- What are the acceptance criteria?

## Creating New Requirements

Use the doc-generator skill or copy from templates:

```bash
# Create a business requirement
python .claude/skills/doc-generator/scripts/create_doc.py \
  --type brd \
  --name my-requirement \
  --title "My Business Requirement"

# Or ask Claude
"Create a BRD for [your requirement]"
```

## Validation

Validate requirements before committing:

```bash
python .claude/skills/validate-docs/scripts/validate_docs.py --dir requirements/
```

## Related Documentation

- [Specifications](../specifications/) - Technical specifications based on these requirements
- [Templates](../templates/) - Templates for creating new requirements
- [Examples](../examples/) - Example requirements documents
