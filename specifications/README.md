# Specifications

This space contains all technical specifications and architecture documentation for the project.

## Organization

### Architecture
System architecture documentation and design decisions.

**Location**: `architecture/`

Includes:
- System overview and architecture diagrams
- Component interactions and dependencies
- Technology stack decisions
- Infrastructure design

### Architecture Decision Records (ADRs)
Significant technical decisions with context, options considered, and rationale.

**Location**: `architecture/adrs/`

Each ADR documents:
- The context and problem
- Options considered with pros/cons
- The decision made and why
- Consequences and trade-offs

**Naming**: Use format `NNN-decision-title.md` (e.g., `001-database-selection.md`)

### Features
Detailed technical specifications for specific features.

**Location**: `features/`

Each feature spec includes:
- Business context and user stories
- Technical architecture and design
- API contracts and data models
- Security and performance requirements
- Implementation guidance for AI assistants
- Testing and deployment strategies

### Technical Patterns
Reusable implementation patterns and best practices.

**Location**: `technical-patterns/`

Documents coding patterns, design patterns, and best practices used across the project.

## Creating New Specifications

Use the doc-generator skill or copy from templates:

```bash
# Create a feature specification
python .claude/skills/doc-generator/scripts/create_doc.py \
  --type feature \
  --name my-feature \
  --title "My Feature"

# Create an ADR
python .claude/skills/doc-generator/scripts/create_doc.py \
  --type adr \
  --name 001-my-decision \
  --title "ADR-001: My Decision"

# Or ask Claude
"Create a feature spec for [your feature]"
"Create an ADR for [your decision]"
```

## Validation

Validate specifications before committing:

```bash
python .claude/skills/validate-docs/scripts/validate_docs.py --dir specifications/
```

## Related Documentation

- [Requirements](../requirements/) - Business and functional requirements driving these specs
- [Templates](../templates/) - Templates for creating new specifications
- [Examples](../examples/) - Example specification documents
