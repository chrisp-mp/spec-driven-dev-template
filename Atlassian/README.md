# Atlassian Integration

**Purpose:** Bidirectional synchronization between local project documentation (.md files) and Atlassian Confluence

**Status:** Initial Setup Complete ✅ | Sync In Progress ⏳

---

## Directory Structure

```
Atlassian/
├── README.md                           # This file
├── Confluence/                         # Confluence sync directory
│   ├── HSBCHKCP/                       # Mirrored Confluence space
│   │   ├── README.md                   # Homepage (synced)
│   │   ├── executive-summary.md        # Synced
│   │   ├── stakeholders.md             # Synced
│   │   ├── problem-statement.md        # Pending
│   │   ├── success-metrics.md          # Pending
│   │   ├── constraints-and-assumptions.md  # Pending
│   │   ├── risks-and-mitigation.md     # Pending
│   │   ├── out-of-scope.md             # Pending
│   │   ├── business-requirements/      # Folder with child pages
│   │   ├── technical-requirements/     # Folder (to be populated)
│   │   └── templates/                  # Confluence-only (not synced)
│   │
│   ├── CONFLUENCE_SPACE_INVENTORY.md   # Complete page listing
│   ├── CONTENT_MAPPING.md              # Mapping local ↔ Confluence
│   ├── CONFLICTS_LOG.md                # Conflict/gap tracking
│   ├── SYNC_STRATEGY.md                # Sync procedures
│   │
│   ├── sync_confluence_to_local.py     # Pull script (template)
│   ├── pull_confluence_space.sh        # Bash helper script
│   └── scripts/                        # Sync automation scripts
│       ├── sync_to_confluence.py       # Push local → Confluence
│       ├── pull_confluence_comments.py # Pull comments
│       └── check_sync_status.py        # Status checker
│
└── Jira/                               # Future: Jira integration
    └── README.md                       # Placeholder
```

---

## Quick Start

### 1. View Confluence Space Mirror

```bash
cd Atlassian/Confluence/HSBCHKCP
ls -la
```

Currently synced pages:
- ✅ Homepage (README.md)
- ✅ Executive Summary
- ✅ Stakeholders
- ⏳ 16 more pages pending sync

### 2. Check Sync Status

```bash
cat Atlassian/Confluence/CONFLUENCE_SPACE_INVENTORY.md
```

### 3. Review Content Mapping

```bash
cat Atlassian/Confluence/CONTENT_MAPPING.md
```

See how local .md files map to Confluence pages.

### 4. Check for Conflicts/Gaps

```bash
cat Atlassian/Confluence/CONFLICTS_LOG.md
```

---

## Sync Workflows

### Local → Confluence (Primary)

**Use Case:** You've updated local .md files and want to push to Confluence

```bash
# Validate markdown
python scripts/validate_markdown.py requirements/

# Sync specific file
cd Atlassian/Confluence
python scripts/sync_to_confluence.py ../../requirements/business-requirements/client-portal-mvp.md

# Or dry-run first
python scripts/sync_to_confluence.py ../../requirements/business-requirements/client-portal-mvp.md --dry-run
```

### Confluence → Local (Feedback)

**Use Case:** Stakeholders have added comments in Confluence; pull for review

```bash
# Pull comments from all pages
cd Atlassian/Confluence
python scripts/pull_confluence_comments.py --all

# Pull comments from specific page
python scripts/pull_confluence_comments.py ../../requirements/business-requirements/client-portal-mvp.md
```

### Check Sync Status

**Use Case:** See which files are out of sync

```bash
cd Atlassian/Confluence
python scripts/check_sync_status.py
```

Output:
```
✓ Synced     | client-portal-mvp.md | Local v5 | Confluence v5 | Last: 2025-10-26
⚠️  Out of Sync | technology-requirements-mvp-to-production.md | Local v1 | Confluence N/A | Last: Never
```

---

## Key Documents

| Document | Purpose | Status |
|----------|---------|--------|
| **CONFLUENCE_SPACE_INVENTORY.md** | Complete list of all Confluence pages with IDs and hierarchy | ✅ Complete |
| **CONTENT_MAPPING.md** | Maps local .md files to Confluence pages; defines sync rules | ✅ Complete |
| **CONFLICTS_LOG.md** | Tracks conflicts and gaps between local and Confluence | ✅ Complete |
| **SYNC_STRATEGY.md** | Detailed sync procedures and automation strategy | ✅ Complete |

---

## Important: Content Flow

### Source of Truth Hierarchy

1. **Local .md files** = **PRIMARY SOURCE OF TRUTH**
   - Git version-controlled
   - Complete technical detail
   - Developer-friendly editing

2. **Confluence** = **COLLABORATION PLATFORM**
   - Stakeholder review and comments
   - Business-friendly viewing
   - Approval workflows

### Sync Direction

```
┌──────────────────┐         ┌──────────────────┐
│  Local .md Files │ ──────> │    Confluence    │
│  (Source of      │  Push   │  (Collaboration) │
│   Truth)         │         │                  │
│                  │ <────── │                  │
│                  │  Pull   │   Comments &     │
│                  │ Feedback│   Feedback       │
└──────────────────┘         └──────────────────┘
```

**Golden Rule:** Content changes happen in local .md → Push to Confluence
Comments and feedback happen in Confluence → Pull to local for review

---

## Current Status

### ✅ Completed

- [x] Confluence space explored and documented
- [x] Directory structure created
- [x] Space inventory created (19 pages identified)
- [x] Content mapping defined
- [x] Conflicts/gaps identified (5 gaps documented)
- [x] Sync strategy documented
- [x] Initial pages synced (3 of 19)

### ⏳ In Progress

- [ ] Complete page sync (16 pages remaining)
  - problem-statement.md
  - success-metrics.md
  - constraints-and-assumptions.md
  - risks-and-mitigation.md
  - out-of-scope.md
  - business-requirements/* (5 pages)
  - technical-requirements (folder + pages to be created)
  - templates/* (keep Confluence-only)

### 📋 Pending Decisions

- [ ] **GAP-001:** Create Technical Requirements pages in Confluence
- [ ] **GAP-002:** Decide persona detail level in Confluence
- [ ] **GAP-003:** Create dedicated Decision Log page
- [ ] **GAP-004:** Add MVP Scope Definition to Confluence

---

## Next Steps

### Immediate (This Week)

1. **Complete initial sync:**
   ```bash
   # Fetch remaining 16 pages from Confluence
   # Save as .md files in HSBCHKCP directory
   # Use MCP confluence_get_page for each page ID
   ```

2. **Resolve GAP-001 (High Priority):**
   - Create Technical Requirements folder structure in Confluence
   - Split `technology-requirements-mvp-to-production.md` into logical pages
   - Push to Confluence

3. **Set up automation:**
   - Create sync scripts (Python + MCP tools)
   - Test dry-run mode
   - Establish daily comment pull schedule

### Short Term (Next 2 Weeks)

4. **Resolve remaining gaps:**
   - GAP-002: Persona detail levels
   - GAP-003: Decision Log page
   - GAP-004: MVP Scope Definition

5. **Establish workflows:**
   - Train team on sync process
   - Document approval workflow
   - Set up weekly sync reviews

### Medium Term (Next Month)

6. **Full automation:**
   - Cron jobs for daily sync checks
   - Git hooks for validation (optional)
   - Weekly status reports

---

## How to Use This System

### For Developers

```bash
# 1. Make changes to local .md files
vim requirements/business-requirements/client-portal-mvp.md

# 2. Commit to git
git add requirements/business-requirements/client-portal-mvp.md
git commit -m "Update user personas section"

# 3. Push to Confluence
cd Atlassian/Confluence
python scripts/sync_to_confluence.py ../../requirements/business-requirements/client-portal-mvp.md

# 4. Check for stakeholder feedback (daily)
python scripts/pull_confluence_comments.py --all
```

### For Stakeholders

1. **View Documentation:** Access Confluence space HSBCHKCP
2. **Provide Feedback:** Add comments to Confluence pages (do NOT edit content directly)
3. **Track Updates:** Developers will sync local changes daily
4. **Approve Changes:** Use Confluence approval workflows

### For Project Leads

```bash
# Check overall sync health
cd Atlassian/Confluence
python scripts/check_sync_status.py

# Review conflicts/gaps
cat CONFLICTS_LOG.md

# Generate status report
python scripts/generate_sync_report.py > weekly_sync_report.md
```

---

## Troubleshooting

### "Confluence page not found"

**Cause:** Page ID in frontmatter doesn't match Confluence

**Solution:**
1. Check CONFLUENCE_SPACE_INVENTORY.md for correct page ID
2. Update frontmatter `confluence_page_id`
3. Retry sync

### "Content divergence detected"

**Cause:** Both local and Confluence modified since last sync

**Solution:**
1. See SYNC_STRATEGY.md "Workflow 3: Manual Conflict Resolution"
2. Use three-way merge
3. Document in CONFLICTS_LOG.md

### "MCP Docker not available"

**Cause:** MCP server not running

**Solution:**
```bash
# Restart MCP server
docker restart mcp_docker

# Verify connection
/mcp
```

---

## FAQ

**Q: Can I edit Confluence pages directly?**
A: Use comments only. Content edits should be made in local .md files and synced.

**Q: How often should I sync?**
A: Push to Confluence after significant local changes. Pull comments daily.

**Q: What if I accidentally edited Confluence directly?**
A: Follow "Manual Conflict Resolution" workflow in SYNC_STRATEGY.md

**Q: Should templates be synced?**
A: No. Templates folder is Confluence-only (Atlassian templates).

**Q: Where is the Jira integration?**
A: Placeholder created. Jira integration is future work.

---

## Resources

- **Confluence Space:** https://tech-synthesis.atlassian.net/wiki/spaces/HSBCHKCP
- **Jira Project:** https://tech-synthesis.atlassian.net/jira/software/projects/HSBCHK/summary
- **MCP Confluence Tools:** See `/mcp` command for available tools
- **Sync Scripts:** `Atlassian/Confluence/scripts/`

---

**Maintained by:** Project Lead
**Last Updated:** 2025-10-26
**Version:** 1.0
