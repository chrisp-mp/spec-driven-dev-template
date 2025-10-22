# Claude Code Skills Structure

This document describes the organization of Claude Code skills and scripts in this project.

## Overview

All scripts have been moved into their respective Claude Code skill directories for better organization and portability. This makes the skills self-contained and reusable across multiple projects.

## Directory Structure

```
.claude/skills/
├── README.md                           # Skills overview and usage guide
├── STRUCTURE.md                        # This file - structure documentation
├── validate-docs/                     # Documentation validation skill
│   ├── SKILL.md                       # Skill instructions for Claude
│   └── scripts/
│       ├── validate_docs.py           # Main validation script
│       └── utils/
│           ├── __init__.py
│           ├── config_loader.py       # Configuration loader
│           ├── markdown_parser.py     # Markdown parsing utilities
│           └── validators.py          # Validation logic
├── confluence-sync/                    # Confluence synchronization skill
│   ├── SKILL.md                       # Skill instructions for Claude
│   └── scripts/
│       └── convert_to_confluence.py   # Confluence sync script (placeholder)
└── doc-generator/                      # Documentation generator skill
    ├── SKILL.md                       # Skill instructions for Claude
    └── scripts/
        └── create_doc.py              # Document creation script
```

## Backward Compatibility

For backward compatibility, wrapper scripts are maintained in the `scripts/` directory:

```
scripts/
├── validate_docs.py            # Wrapper → .claude/skills/validate-docs/scripts/validate_docs.py
├── convert_to_confluence.py    # Wrapper → .claude/skills/confluence-sync/scripts/convert_to_confluence.py
└── utils/                      # Kept for reference (symlink or copy from validate-docs)
```

These wrappers:
- Forward all calls to the actual scripts in skill directories
- Maintain compatibility with existing GitHub Actions workflows
- Allow gradual migration of tooling and documentation
- Ensure existing commands continue to work

## Running Scripts

### Option 1: Direct Execution (Recommended)

Run scripts directly from skill directories:

```bash
# Validation
python .claude/skills/validate-docs/scripts/validate_docs.py

# Confluence sync
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py

# Document generation
python .claude/skills/doc-generator/scripts/create_doc.py --type feature --name my-feature
```

### Option 2: Via Wrappers (Backward Compatible)

Use existing commands that work via wrappers:

```bash
# Validation (via wrapper)
python scripts/validate_docs.py

# Confluence sync (via wrapper)
python scripts/convert_to_confluence.py
```

### Option 3: Via Claude Code Skills (Best)

Simply ask Claude naturally:

```
"Validate my documentation"
"Create a feature spec for user authentication"
"Sync the requirements to Confluence"
```

Claude will automatically use the appropriate skill.

## Skill Organization Benefits

### 1. Self-Contained

Each skill is completely self-contained:
- All code and dependencies in one directory
- SKILL.md provides complete instructions
- Can be copied to other projects as-is

### 2. Portable

Skills can be reused across projects:
- Copy entire skill directory to new project
- No changes needed to scripts
- Configuration stays in `.confluence/config.yml`

### 3. Discoverable

Claude Code automatically discovers skills:
- Reads SKILL.md descriptions
- Activates based on user requests
- Progressive disclosure of resources

### 4. Maintainable

Clear separation of concerns:
- Each skill has single responsibility
- Scripts organized by skill
- Easy to update and test

## How It Works

### For Claude Code

1. **Skill Discovery**: Claude reads SKILL.md frontmatter from all skills
2. **Activation**: When user request matches description, skill activates
3. **Progressive Loading**: Claude loads only needed resources
4. **Execution**: Claude follows instructions in SKILL.md

### For Developers

1. **Direct Script Execution**: Run scripts from skill directories
2. **Wrapper Compatibility**: Existing commands still work
3. **GitHub Actions**: Workflows use wrappers (no changes needed)
4. **Documentation**: All instructions in SKILL.md

### For CI/CD

1. **GitHub Actions**: Continue using `scripts/validate_docs.py`
2. **Pre-commit Hooks**: Update to use skill scripts directly
3. **Automation**: Point to `.claude/skills/.../scripts/` paths

## Migration Path

### Already Migrated

- ✅ `validate_docs.py` → `.claude/skills/validate-docs/scripts/`
- ✅ `utils/` modules → `.claude/skills/validate-docs/scripts/utils/`
- ✅ Backward-compatible wrappers created
- ✅ GitHub Actions workflow updated
- ✅ SKILL.md files updated with correct paths

### To Be Implemented

- ⏳ Full `convert_to_confluence.py` implementation
- ⏳ Confluence API wrapper and markdown converter
- ⏳ Pre-commit hooks updated to use skill scripts
- ⏳ Additional skills as needed

## Configuration

All skills use the same configuration file:

```
.confluence/config.yml
```

This ensures:
- Consistent behavior across skills
- Single source of truth for settings
- Easy updates to configuration

## Adding New Skills

To add a new skill:

1. **Create Directory Structure**
   ```bash
   mkdir -p .claude/skills/my-skill/scripts
   ```

2. **Create SKILL.md**
   ```yaml
   ---
   name: My Skill
   description: What it does and when to use it
   allowed-tools: Read, Write, Bash
   ---

   # My Skill
   [Instructions for Claude]
   ```

3. **Add Scripts**
   ```bash
   # Create your scripts
   touch .claude/skills/my-skill/scripts/my_script.py
   chmod +x .claude/skills/my-skill/scripts/my_script.py
   ```

4. **Update Documentation**
   - Add skill to `.claude/skills/README.md`
   - Document usage and examples
   - Test with Claude

5. **Create Wrapper (Optional)**
   ```bash
   # For backward compatibility
   touch scripts/my_script.py
   ```

## Testing Skills

### Test Skill Activation

Ask Claude:
```
"Use the validate-docs skill to check my files"
"Help me create a new feature spec"
```

### Test Scripts Directly

```bash
# Test validation
python .claude/skills/validate-docs/scripts/validate_docs.py --help

# Test doc generation
python .claude/skills/doc-generator/scripts/create_doc.py --help

# Test sync (placeholder)
python .claude/skills/confluence-sync/scripts/convert_to_confluence.py --help
```

### Test Wrappers

```bash
# Should work identically to direct execution
python scripts/validate_docs.py --help
python scripts/convert_to_confluence.py --help
```

## Troubleshooting

### Skill Not Activating

1. Check SKILL.md description is specific
2. Use explicit request: "Use the validate-docs skill"
3. Verify SKILL.md has valid YAML frontmatter

### Script Not Found

1. Verify you're in project root: `pwd`
2. Check skill exists: `ls .claude/skills/`
3. Check script exists: `ls .claude/skills/validate-docs/scripts/`

### Import Errors

1. Install dependencies: `pip install -r requirements.txt`
2. Check Python path includes skill scripts directory
3. Verify utils modules are in correct location

### Wrapper Not Working

1. Check wrapper script is executable: `chmod +x scripts/validate_docs.py`
2. Verify skill script exists at target location
3. Check Python path is set correctly in wrapper

## Future Enhancements

### Planned

- Complete Confluence sync implementation
- Add jira-integration skill for issue management
- Create microsoft-integration skill for Excel/PowerPoint
- Add documentation-template skill for new templates

### Considerations

- Keep skills focused and single-purpose
- Maintain backward compatibility via wrappers
- Document all skills in README.md
- Test skills regularly

## Resources

- [Claude Code Skills Documentation](https://docs.claude.com/en/docs/claude-code/skills)
- [Skills README](.claude/skills/README.md)
- [Individual Skill Documentation](validate-docs/SKILL.md)
- [Project Configuration](../.confluence/config.yml)

## Summary

The new structure:
- ✅ Makes skills self-contained and portable
- ✅ Maintains backward compatibility
- ✅ Improves discoverability for Claude
- ✅ Simplifies maintenance and updates
- ✅ Enables reuse across projects

All existing commands continue to work, and new Claude-native usage is now available.
