# Claude Code Skills for Documentation System

This directory contains Claude Code skills that provide specialized capabilities for managing documentation in this project. These skills are automatically available when using Claude Code in this repository.

## Available Skills

### 1. Validate Documentation (`validate-docs`)

**Purpose**: Validates markdown documentation for proper structure, metadata, and Confluence compatibility.

**Use When**:
- Checking if documentation is ready to commit
- Verifying frontmatter is complete and valid
- Finding broken cross-references
- Ensuring Confluence compatibility

**Triggers**:
- "validate the documentation"
- "check if my spec is valid"
- "verify the markdown files"
- "are there any documentation errors?"

**Key Features**:
- Frontmatter validation (required fields, YAML syntax)
- Cross-reference checking (broken links)
- Confluence compatibility checks
- Auto-fix for common issues
- Detailed error reporting

**Example Usage**:
```
User: "Validate all the feature specs"
Claude: [Uses validate-docs skill to run validation script and report results]
```

### 2. Confluence Sync (`confluence-sync`)

**Purpose**: Syncs validated markdown documentation to Confluence spaces.

**Use When**:
- Publishing documentation to Confluence
- Updating Confluence pages from markdown
- Setting up automated documentation sync
- Migrating documentation to Confluence

**Triggers**:
- "sync to Confluence"
- "publish the documentation"
- "update Confluence pages"
- "upload docs to Confluence"

**Key Features**:
- Markdown to Confluence conversion
- Page hierarchy management
- Metadata and label application
- Cross-reference resolution
- Dry-run mode for testing

**Example Usage**:
```
User: "Sync the feature specs to Confluence"
Claude: [Uses confluence-sync skill to convert and upload documentation]
```

### 3. Documentation Generator (`doc-generator`)

**Purpose**: Creates new documentation from templates with proper structure and metadata.

**Use When**:
- Starting a new feature specification
- Creating a business requirements document
- Writing an architecture decision record
- Documenting a technical pattern

**Triggers**:
- "create a new spec"
- "I need a BRD for..."
- "create an ADR for..."
- "document this pattern"
- "start a feature specification"

**Key Features**:
- Template selection guidance
- Automatic frontmatter generation
- File naming and location management
- Section structure guidance
- Integration with validation

**Example Usage**:
```
User: "Create a feature spec for user authentication"
Claude: [Uses doc-generator skill to copy template and set up the document]
```

## How Skills Work

### Automatic Activation

Claude Code automatically loads and uses these skills based on:
1. **Skill descriptions**: Claude reads the `description` field to determine when to activate
2. **Context matching**: Claude matches your requests to skill capabilities
3. **Tool restrictions**: Skills can limit which tools Claude can use (read-only, etc.)

### Three-Level Loading

Skills use progressive disclosure to minimize context usage:

1. **Level 1 - Metadata** (always loaded): YAML frontmatter (~100 tokens)
2. **Level 2 - Instructions** (loaded when triggered): Main SKILL.md content (under 5k tokens)
3. **Level 3 - Resources** (loaded as needed): Additional reference files

### Project vs Personal Skills

- **Project Skills** (this directory): Shared with entire team via git
- **Personal Skills** (`~/.claude/skills/`): Your personal customizations

## Skill Structure

Each skill is a directory containing:

```
skill-name/
├── SKILL.md          # Required: Instructions and examples
└── resources/        # Optional: Reference files, scripts, templates
```

### SKILL.md Format

```markdown
---
name: Skill Name
description: What it does and when Claude should use it
allowed-tools: Read, Write, Bash  # Optional: Restrict tools
---

# Skill Name

## When to Use This Skill
[Clear triggers and use cases]

## What This Skill Does
[Capabilities and features]

## Instructions for Claude
[Step-by-step guidance]

## Examples
[Concrete examples]
```

## Using the Skills

### For Users

Simply ask Claude naturally:

```
"Validate my documentation"
"Create a new feature spec for task management"
"Sync the requirements to Confluence"
```

Claude will automatically activate the appropriate skill.

### For Developers

To modify or extend a skill:

1. **Edit SKILL.md**: Update instructions or examples
2. **Add resources**: Place reference files in skill directory
3. **Test**: Ask Claude to use the skill and verify behavior
4. **Commit**: Skills are versioned with the project

## Skill Development Guidelines

### Writing Good Descriptions

The `description` field is crucial for skill discovery:

✅ Good: "Validates markdown documentation files for proper frontmatter, metadata, cross-references, and Confluence compatibility. Use this skill when the user asks to validate documentation, check specs, verify markdown files, or ensure documentation quality."

❌ Bad: "Validates documentation files."

Include:
- What the skill does
- When Claude should use it
- Key trigger phrases

### Writing Clear Instructions

Structure instructions for Claude to follow:

```markdown
## Instructions for Claude

When the user asks to [trigger], follow these steps:

1. **Step Name**
   ```bash
   # Command to run
   ```
   [What to check/verify]

2. **Next Step**
   [Instructions]

3. **Report Results**
   [How to communicate to user]
```

### Tool Restrictions

Use `allowed-tools` to create focused skills:

- **Read-only skills**: `allowed-tools: Read, Grep, Glob`
- **Safe modification**: `allowed-tools: Read, Write, Edit`
- **Full access**: Omit `allowed-tools` field

### Testing Skills

Test by asking Claude to use the skill:

1. **Direct request**: "Use the validate-docs skill to check my files"
2. **Natural language**: "Are there any errors in my documentation?"
3. **Verify**: Check that Claude follows the skill instructions
4. **Iterate**: Update SKILL.md based on behavior

## Integration with Project Tools

These skills integrate with:

- **Validation Script**: `scripts/validate_docs.py`
- **Sync Script**: `scripts/convert_to_confluence.py` (when implemented)
- **Templates**: `templates/*.md`
- **Configuration**: `.confluence/config.yml`

## Sharing Skills with Team

Skills in `.claude/skills/` are:
- ✅ Version controlled with git
- ✅ Automatically available to team members
- ✅ Consistent across the team
- ✅ Documented and discoverable

When a team member pulls the repository, they get all project skills automatically.

## Troubleshooting

### Skill Not Activating

If Claude doesn't use a skill when expected:

1. **Check description**: Make it more specific with trigger phrases
2. **Be explicit**: "Use the validate-docs skill..."
3. **Verify structure**: Ensure SKILL.md has valid frontmatter
4. **Check tools**: Verify allowed-tools don't conflict

### Skill Errors

If a skill produces errors:

1. **Check script paths**: Verify scripts exist at specified locations
2. **Check dependencies**: Ensure Python packages installed
3. **Check permissions**: Scripts need execute permissions
4. **Check environment**: Environment variables set correctly

### Modifying Skills

To change skill behavior:

1. Edit the SKILL.md file
2. Update instructions or examples
3. Test with Claude
4. Commit changes

Changes take effect immediately (no restart needed).

## Advanced Usage

### Combining Skills

Claude can chain skills together:

```
User: "Create a new feature spec and validate it"
Claude:
1. Uses doc-generator to create spec
2. Uses validate-docs to check it
3. Reports results
```

### Custom Workflows

Skills can encode team workflows:

```markdown
## Instructions for Claude

When creating a new feature spec:
1. Use doc-generator to create from template
2. Help user fill in all sections
3. Run validate-docs to check completeness
4. Offer to create related Jira issue
5. Suggest next steps
```

### Skill Resources

Add reference files to skills:

```
validate-docs/
├── SKILL.md
└── resources/
    ├── validation-rules.md
    ├── common-errors.md
    └── examples/
```

Claude loads these as needed.

## Best Practices

1. **Keep skills focused**: One clear purpose per skill
2. **Write clear descriptions**: Include trigger phrases
3. **Provide examples**: Show concrete usage
4. **Test thoroughly**: Verify skills work as expected
5. **Document changes**: Update SKILL.md when modifying
6. **Version control**: Commit skills with project
7. **Team alignment**: Ensure team understands available skills

## Resources

- [Claude Code Skills Documentation](https://docs.claude.com/en/docs/claude-code/skills)
- Project Templates: `templates/`
- Validation Script: `scripts/validate_docs.py`
- Configuration: `.confluence/config.yml`

## Support

Questions about skills?
- Check skill SKILL.md for detailed instructions
- Review examples in the skill
- Ask Claude: "How do I use the [skill-name] skill?"

---

**Note**: These skills are designed specifically for this documentation system and may reference project-specific scripts, templates, and configurations.
