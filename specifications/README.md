# HSBC Portal - Technical Specifications

This space contains technical specifications, architecture documentation, and implementation guidance for the HSBC Client Portal MVP.

## Overview

This space provides comprehensive technical documentation including system architecture, feature specifications, architecture decision records (ADRs), and reusable technical patterns. All documentation is designed to support AI-first development workflows with Claude Code and similar tools.

## Contents

### [Architecture](architecture/)

System architecture, design principles, and foundational technical decisions.

**Key Documents:**
- System overview and architecture
- Technology stack and infrastructure design
- Security architecture
- Data architecture

#### [Architecture Decision Records (ADRs)](architecture/adrs/)

Detailed records of significant architectural decisions with context, options considered, and rationale.

**Key ADRs:**
- ADR-001: Google Cloud Platform selection
- ADR-002: Cloud storage strategy
- ADR-003: Authentication and authorization approach

### [Feature Specifications](features/)

Detailed technical specifications for all portal features including:
- API contracts and data models
- Frontend components and user flows
- Security and performance requirements
- Testing and deployment guidance
- AI build instructions

**Key Features:**
- Client Document Inventory
- Mandate Onboarding Dashboard
- KPI Management Dashboard
- Client Reporting Module

### [Technical Patterns](technical-patterns/)

Reusable technical patterns, code examples, and implementation guidelines.

**Pattern Categories:**
- API design patterns
- Data access patterns
- Security patterns
- Integration patterns
- Frontend patterns

## Document Organization

### Feature Specifications

Each feature spec includes:

1. **Business Context** - User stories and success metrics
2. **Technical Specification** - Architecture, data models, APIs
3. **Security Requirements** - Authentication, encryption, threat mitigation
4. **Performance Requirements** - Response times, throughput, scalability
5. **AI Build Instructions** - Step-by-step implementation guidance
6. **Testing Requirements** - Unit, integration, performance, security tests
7. **Deployment** - Strategy, configuration, monitoring

### Architecture Decision Records

Each ADR documents:

1. **Context** - Problem statement and background
2. **Decision Drivers** - Technical and business factors
3. **Options Considered** - Alternatives with pros/cons
4. **Decision Outcome** - Choice made and rationale
5. **Consequences** - Expected positive and negative outcomes
6. **Implementation Notes** - How to implement the decision

### Technical Patterns

Each pattern includes:

1. **Intent** - What problem does this solve?
2. **When to Use** - Appropriate use cases
3. **Implementation** - Code examples in Python and TypeScript
4. **Real-World Examples** - Links to actual implementations
5. **Testing Strategy** - How to test this pattern
6. **Common Pitfalls** - Mistakes to avoid

## How to Use This Space

### For AI Assistants (Claude Code, Copilot, etc.)

Feature specifications are designed for AI consumption:

- **AI Build Instructions** section provides step-by-step implementation guidance
- **Reference Implementations** link to working code examples
- **Code Style & Patterns** define technical standards
- **Common Pitfalls** highlight mistakes to avoid

When implementing a feature:
1. Read the complete feature specification
2. Follow the AI Build Instructions section
3. Reference related ADRs for architectural context
4. Use Technical Patterns for common implementations
5. Validate against all acceptance criteria

### For Developers

- Review feature specs before starting work
- Understand the "why" through ADRs
- Apply technical patterns for consistency
- Use code examples as starting points
- Validate implementations against requirements

### For Architects

- Create ADRs for significant technical decisions
- Document technical patterns for reuse
- Review feature specs for architectural consistency
- Maintain system architecture documentation

### For Technical Leads

- Use feature specs for sprint planning and estimation
- Review ADRs to understand past decisions
- Guide implementation using technical patterns
- Ensure specs stay current with actual implementation

## Creating New Specifications

### Feature Specification

1. **Copy the template:** [Feature Spec Template](../templates/feature-spec-template.md)
2. **Fill in all sections** - Business context through deployment
3. **Add AI build instructions** - Critical for AI-first development
4. **Include API contracts** - Complete request/response examples
5. **Define data models** - All entities with relationships
6. **Specify security** - Authentication, authorization, threats
7. **Add test requirements** - Unit, integration, performance, security
8. **Validate** - Run validation script before committing

### Architecture Decision Record

1. **Copy the template:** [ADR Template](../templates/adr-template.md)
2. **Use ADR numbering** - Sequential (ADR-001, ADR-002, etc.)
3. **Describe context** - What problem requires a decision?
4. **List options** - At least 2-3 alternatives with pros/cons
5. **Document decision** - What was chosen and why?
6. **Note consequences** - Both positive and negative
7. **Get approval** - Update approval section with stakeholders

### Technical Pattern

1. **Copy the template:** [Pattern Template](../templates/technical-pattern-template.md)
2. **Define the problem** - What does this pattern solve?
3. **Show when to use** - Clear guidance on applicability
4. **Provide code examples** - Python and TypeScript implementations
5. **Link to real usage** - Reference actual implementations
6. **Document pitfalls** - Common mistakes to avoid
7. **Add tests** - How to validate the pattern

## Document Status

All specifications track status in frontmatter:

- **draft** - Initial creation, not yet reviewed
- **in-review** - Under technical review
- **approved** - Approved and ready for implementation
- **implemented** - Built, tested, and deployed
- **deprecated** - No longer in use

## Cross-Referencing

Link between documents using relative paths:

```markdown
See also:
- [ADR-001: GCP Selection](architecture/adrs/adr-001-gcp-selection.md)
- [Document Inventory Feature](features/client-document-inventory.md)
- [API Design Pattern](technical-patterns/api-design-pattern.md)
```

The sync tool will convert these to Confluence page links automatically.

## Version Control

All specifications are version-controlled in Git:

- Create feature branches for new specs
- Submit pull requests for review
- Merge to main after approval
- Confluence automatically syncs on merge

## Code Standards

All code in specifications follows these standards:

**Python:**
- PEP 8 style guide
- Type hints for all functions
- Docstrings (Google style)
- Pytest for testing

**TypeScript:**
- ESLint configuration
- Strict type checking
- TSDoc comments
- Jest for testing

## Related Spaces

- [Requirements](../requirements/) - Business and functional requirements
- [Examples](../examples/) - Complete example documents
- [Templates](../templates/) - Document templates

## Questions or Feedback

For technical questions or to suggest improvements:
- Contact Technical Lead: [tech-lead@company.com]
- Architecture discussion: [Slack #architecture channel]
- Open an issue: [Link to issue tracker]

## Quick Links

- [System Architecture Overview](architecture/system-overview.md)
- [ADR Index](architecture/adrs/)
- [Feature List](features/)
- [Pattern Catalog](technical-patterns/)
