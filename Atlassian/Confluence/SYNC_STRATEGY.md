# Confluence Sync Strategy

**Purpose:** Define procedures for bidirectional synchronization between local .md files and Confluence space HSBCHKCP

**Version:** 1.0
**Last Updated:** 2025-10-26
**Owner:** Project Lead

---

## Overview

This document outlines the strategy for maintaining synchronized content between:
- **Local Repository:** Git-tracked markdown files in `hsbc-hk-client-portal/requirements/`
- **Confluence Space:** HSBCHKCP (HSBCHK-Client-Portal)

### Synchronization Goals

1. **Single Source of Truth:** Local .md files are authoritative for content
2. **Stakeholder Collaboration:** Confluence provides commenting and review capabilities
3. **Version Control:** Git tracks all changes with full history
4. **Conflict Prevention:** Clear workflows prevent divergence
5. **Automation:** Scripts reduce manual sync effort

---

## Sync Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Local Git Repository                         │
│  requirements/                                                   │
│  ├── business-requirements/client-portal-mvp.md  (source)       │
│  └── technology-requirements-mvp-to-production.md (source)      │
│                                                                  │
│  Atlassian/Confluence/                                          │
│  ├── HSBCHKCP/                    (mirror)                      │
│  ├── CONTENT_MAPPING.md           (mapping rules)               │
│  ├── CONFLICTS_LOG.md             (conflict tracking)           │
│  └── sync scripts                 (automation)                  │
└─────────────────────────────────────────────────────────────────┘
                          ↕ Bi-directional Sync
┌─────────────────────────────────────────────────────────────────┐
│              Confluence Space: HSBCHKCP                          │
│  - Business Requirements (folder)                               │
│  - Technical Requirements (folder)                              │
│  - Templates (folder)                                           │
│  - Stakeholder comments and feedback                            │
└─────────────────────────────────────────────────────────────────┘
```

---

## Sync Workflows

### Workflow 1: Local → Confluence (Primary Push)

**Trigger:** Content updated in local .md files

**Process:**

1. **Pre-Sync Validation**
   ```bash
   # Validate markdown syntax
   python scripts/validate_markdown.py requirements/

   # Check for merge conflicts
   git status
   ```

2. **Prepare Content**
   ```bash
   # Strip frontmatter for Confluence upload
   # Convert badges to Confluence macros
   # Transform cross-references
   python scripts/prepare_for_confluence.py <file.md>
   ```

3. **Upload to Confluence**
   ```python
   # Using MCP Confluence tools
   mcp__MCP_DOCKER__confluence_update_page(
       page_id=confluence_page_id,
       title=title,
       content=converted_markdown
   )
   ```

4. **Update Local Metadata**
   ```yaml
   # Update frontmatter in local .md
   last_synced: "2025-10-26T12:00:00Z"
   confluence_version: 6
   ```

5. **Commit Changes**
   ```bash
   git add <file.md>
   git commit -m "Sync to Confluence: <page-title> (v6)"
   git push
   ```

**Frequency:** On-demand after significant local changes

**Automation Level:** Semi-automated (manual trigger, automated execution)

---

### Workflow 2: Confluence → Local (Feedback Pull)

**Trigger:** Daily scheduled check OR manual pull request

**Process:**

1. **Check for Confluence Updates**
   ```python
   # Get page version from Confluence
   page_data = mcp__MCP_DOCKER__confluence_get_page(page_id=page_id)
   confluence_version = page_data['version']

   # Compare with local frontmatter
   local_version = read_frontmatter(local_file)['confluence_version']

   if confluence_version > local_version:
       # Update detected
       flag_for_review()
   ```

2. **Extract Comments**
   ```python
   # Pull all comments from Confluence
   comments = mcp__MCP_DOCKER__confluence_get_comments(page_id=page_id)

   # Save to separate comments file
   save_comments(f"{local_file}.comments.md", comments)
   ```

3. **Manual Review**
   ```bash
   # Developer reviews Confluence changes
   # Decides: merge content OR keep local OR manual merge needed
   ```

4. **Merge Decision**
   - **If content unchanged:** Update `last_synced` only
   - **If comments only:** Save comments, no content merge
   - **If content changed:** Manual merge required (see Workflow 3)

5. **Commit**
   ```bash
   git add <file.md> <file.md>.comments.md
   git commit -m "Pull feedback from Confluence: <page-title>"
   git push
   ```

**Frequency:** Daily automated check at 8:00 AM HKT

**Automation Level:** Fully automated with manual review gates

---

### Workflow 3: Manual Conflict Resolution

**Trigger:** Detected divergence between local and Confluence

**Process:**

1. **Detect Conflict**
   ```python
   # Automated check identifies:
   # - Different content between local and Confluence
   # - Both modified since last sync
   # - last_synced < confluence_version
   ```

2. **Extract Both Versions**
   ```bash
   # Save Confluence version
   python scripts/pull_confluence.py --page-id <id> --output confluence_version.md

   # Compare with local
   git diff HEAD confluence_version.md
   ```

3. **Three-Way Merge**
   ```bash
   # Use merge tool
   git merge-file local.md base.md confluence_version.md

   # OR manual merge in editor
   code --diff local.md confluence_version.md
   ```

4. **Resolve and Document**
   - Manually merge content
   - Document decision in CONFLICTS_LOG.md
   - Update frontmatter with resolution notes

5. **Push Resolution**
   ```bash
   # Commit merged content
   git add local.md CONFLICTS_LOG.md
   git commit -m "Resolve conflict: <page-title> - [resolution strategy]"

   # Update Confluence with merged content
   python scripts/push_to_confluence.py local.md
   ```

**Frequency:** As needed when conflicts detected

**Automation Level:** Manual (tool-assisted)

---

## Sync Scripts

### Script 1: `sync_to_confluence.py`

**Purpose:** Push local .md file to Confluence

```python
#!/usr/bin/env python3
"""
Sync local markdown file to Confluence page
Usage: python sync_to_confluence.py <file.md> [--dry-run]
"""

import sys
import yaml
import frontmatter
from pathlib import Path

def main(filepath, dry_run=False):
    # 1. Read local file
    post = frontmatter.load(filepath)
    content = post.content
    metadata = post.metadata

    # 2. Extract Confluence metadata
    page_id = metadata.get('confluence_page_id')
    if not page_id:
        print(f"Error: No confluence_page_id in frontmatter")
        sys.exit(1)

    # 3. Transform content
    confluence_content = transform_markdown_to_confluence(content)

    # 4. Update Confluence (via MCP)
    if not dry_run:
        result = update_confluence_page(page_id, confluence_content)
        print(f"✓ Updated Confluence page {page_id}")

        # 5. Update local metadata
        metadata['last_synced'] = datetime.now().isoformat()
        metadata['confluence_version'] = result['version']
        save_with_frontmatter(filepath, content, metadata)
    else:
        print(f"[DRY RUN] Would update page {page_id}")
        print(confluence_content[:200] + "...")

if __name__ == "__main__":
    main(sys.argv[1])
```

---

### Script 2: `pull_confluence_comments.py`

**Purpose:** Pull comments from Confluence for review

```python
#!/usr/bin/env python3
"""
Pull comments from Confluence page
Usage: python pull_confluence_comments.py <file.md>
"""

def main(filepath):
    # 1. Read local file metadata
    post = frontmatter.load(filepath)
    page_id = post.metadata.get('confluence_page_id')

    # 2. Pull comments via MCP
    comments = mcp_get_comments(page_id)

    # 3. Save to .comments.md file
    comments_file = filepath.replace('.md', '.comments.md')
    with open(comments_file, 'w') as f:
        f.write(f"# Comments for {post.metadata['title']}\n\n")
        f.write(f"**Confluence Page:** {post.metadata['confluence_url']}\n")
        f.write(f"**Comments Pulled:** {datetime.now().isoformat()}\n\n")

        for comment in comments:
            f.write(f"## Comment by {comment['author']} - {comment['created']}\n\n")
            f.write(f"{comment['body']}\n\n")
            f.write("---\n\n")

    print(f"✓ Saved {len(comments)} comments to {comments_file}")
```

---

### Script 3: `check_sync_status.py`

**Purpose:** Check sync status for all files

```python
#!/usr/bin/env python3
"""
Check sync status of all Confluence-mapped files
Usage: python check_sync_status.py
"""

def main():
    # 1. Read content mapping
    mapping = read_content_mapping('CONTENT_MAPPING.md')

    # 2. For each mapped file
    for local_file, confluence_page_id in mapping.items():
        # Check local version
        local_meta = read_frontmatter(local_file)
        local_version = local_meta.get('confluence_version', 0)
        last_synced = local_meta.get('last_synced', 'Never')

        # Check Confluence version
        page = mcp_get_page(confluence_page_id)
        confluence_version = page['version']

        # Compare
        status = "✓ Synced" if local_version == confluence_version else "⚠️  Out of Sync"

        print(f"{status} | {local_file} | Local v{local_version} | Confluence v{confluence_version} | Last sync: {last_synced}")
```

---

## Automation Schedule

| Task | Frequency | Script | Trigger |
|------|-----------|--------|---------|
| **Pull Confluence Comments** | Daily 8:00 AM HKT | `pull_confluence_comments.py` | Cron job |
| **Check Sync Status** | Daily 9:00 AM HKT | `check_sync_status.py` | Cron job |
| **Push to Confluence** | On-demand | `sync_to_confluence.py` | Manual (git hook optional) |
| **Conflict Detection** | Daily 9:30 AM HKT | `detect_conflicts.py` | Cron job |
| **Weekly Status Report** | Monday 10:00 AM HKT | `generate_sync_report.py` | Cron job |

---

## Version Control Integration

### Git Hooks

**Pre-Commit Hook** (Optional)
```bash
#!/bin/bash
# .git/hooks/pre-commit

# Validate markdown files
python scripts/validate_markdown.py --staged

# Check for unresolved conflicts
grep -r "<<<<<<< HEAD" requirements/ && {
    echo "Error: Unresolved merge conflicts detected"
    exit 1
}
```

**Post-Commit Hook** (Optional)
```bash
#!/bin/bash
# .git/hooks/post-commit

# Auto-sync to Confluence if frontmatter has confluence_page_id
# Disabled by default - enable for auto-sync workflow
```

### Git Commit Message Format

```
[SYNC] <action>: <page-title> (<version>)

<action>:
- Push: Pushed local changes to Confluence
- Pull: Pulled comments/feedback from Confluence
- Resolve: Resolved merge conflict
- Create: Created new Confluence page

Examples:
[SYNC] Push: Executive Summary (v6)
[SYNC] Pull: Functional Requirements - Added stakeholder comments
[SYNC] Resolve: Data Architecture - Merged local and Confluence changes
```

---

## Best Practices

### Do's ✅

1. **Always validate markdown before syncing**
   - Run `validate_markdown.py` before pushing

2. **Update last_synced timestamp**
   - Keeps sync status accurate

3. **Document conflicts in CONFLICTS_LOG.md**
   - Maintains historical record

4. **Use dry-run mode first**
   - Test sync before committing

5. **Pull comments regularly**
   - Don't let stakeholder feedback go stale

6. **Review Confluence changes before merging**
   - Manual gate prevents accidental overwrites

### Don'ts ❌

1. **Don't edit Confluence pages directly for content**
   - Use comments for feedback only
   - Content edits should be local → Confluence

2. **Don't force-push without checking conflicts**
   - Could overwrite stakeholder input

3. **Don't skip conflict resolution**
   - Address divergence immediately

4. **Don't delete Confluence pages manually**
   - Use sync process to manage lifecycle

5. **Don't commit without updating frontmatter**
   - Breaks sync tracking

---

## Troubleshooting

### Issue: Sync fails with "Page not found"

**Cause:** `confluence_page_id` in frontmatter doesn't exist

**Solution:**
1. Check Confluence space for page
2. Update page ID in frontmatter
3. Or create new page with `mcp__MCP_DOCKER__confluence_create_page`

---

### Issue: Content differs but both versions look correct

**Cause:** Simultaneous edits (local + Confluence)

**Solution:**
1. Use three-way merge workflow
2. Manually merge best of both
3. Document decision in CONFLICTS_LOG.md
4. Push merged version to Confluence

---

### Issue: Comments not appearing after pull

**Cause:** Comment permissions or API access issue

**Solution:**
1. Check MCP Docker container is running
2. Verify Confluence API token has comment read permission
3. Check page_id is correct

---

## Rollback Procedures

### Rollback Local Changes

```bash
# Rollback to previous git commit
git log --oneline -n 10  # Find commit hash
git revert <commit-hash>
git push
```

### Rollback Confluence Changes

```python
# Restore previous Confluence version
page_history = mcp_get_page_history(page_id)
previous_version = page_history[-2]  # Second to last version

mcp_restore_page_version(page_id, previous_version['number'])
```

---

## Metrics and Monitoring

### Sync Health Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Sync Lag** | < 24 hours | Time since last sync |
| **Conflict Rate** | < 5% of syncs | Conflicts / Total syncs |
| **Comment Response Time** | < 3 days | Time to address Confluence comments |
| **Sync Success Rate** | > 95% | Successful syncs / Total attempts |

### Weekly Sync Report

Generated every Monday at 10:00 AM HKT:

```markdown
# Weekly Sync Report - Week of YYYY-MM-DD

## Summary
- Total Files Tracked: XX
- Files Synced This Week: XX
- Conflicts Resolved: XX
- Comments Pulled: XX
- Pages Updated: XX

## Sync Status by File
| File | Last Synced | Local v. | Confluence v. | Status |
|------|-------------|----------|---------------|--------|
| ... | ... | ... | ... | ... |

## Active Conflicts
[List from CONFLICTS_LOG.md]

## Recommendations
[Action items for next week]
```

---

## Contact and Support

**Sync Issues:** Project Lead / Wilson TAI
**Confluence Access:** Siu Kit FONG
**Git/Version Control:** Development Team

---

**Related Documents:**
- CONTENT_MAPPING.md - Content mapping rules
- CONFLICTS_LOG.md - Conflict tracking
- CONFLUENCE_SPACE_INVENTORY.md - Page inventory

**Version History:**
- v1.0 (2025-10-26): Initial sync strategy
