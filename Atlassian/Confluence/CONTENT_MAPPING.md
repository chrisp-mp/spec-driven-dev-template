# Content Mapping: Local .md Files ↔ Confluence Space

**Purpose:** Map content between local project markdown files and Confluence pages for bi-directional sync

**Last Updated:** 2025-10-26

---

## Mapping Strategy

### Source Documents (Local Project)
1. `requirements/technology-requirements-mvp-to-production.md` - **Authoritative** technical requirements
2. `requirements/business-requirements/client-portal-mvp.md` - **Authoritative** business requirements

### Destination (Confluence HSBCHKCP Space)
- Confluence pages organized by business requirements and technical specifications

---

## Content Mapping Table

| Local File | Section | Confluence Page | Page ID | Sync Direction | Notes |
|------------|---------|-----------------|---------|----------------|-------|
| **business-requirements/client-portal-mvp.md** | | | | | |
| | Executive Summary | executive-summary.md | 4554757 | ➡️ Local → Confluence | Business vision |
| | Problem Statement | problem-statement.md | 4685838 | ➡️ Local → Confluence | Current challenges |
| | Stakeholders | stakeholders.md | 4554774 | ➡️ Local → Confluence | Project team |
| | User Personas | business-requirements/user-personas.md | 4522344 | ➡️ Local → Confluence | 5 personas detailed |
| | Use Cases | business-requirements/use-cases.md | 4685874 | ➡️ Local → Confluence | 4 primary workflows |
| | Functional Requirements | business-requirements/functional-requirements.md | 4522309 | ➡️ Local → Confluence | Core functionality |
| | Non-Functional Requirements | business-requirements/non-functional-requirements.md | 4554811 | ➡️ Local → Confluence | Performance, security |
| | Success Metrics | success-metrics.md | 4685856 | ➡️ Local → Confluence | KPIs and targets |
| | Constraints and Assumptions | constraints-and-assumptions.md | 4522326 | ➡️ Local → Confluence | Project boundaries |
| | Risks and Mitigation | risks-and-mitigation.md | 4587882 | ➡️ Local → Confluence | Risk register |
| | Out of Scope | out-of-scope.md | 4554829 | ➡️ Local → Confluence | Exclusions |
| | | | | | |
| **technology-requirements-mvp-to-production.md** | | | | | |
| | Section 1: Service Overview | technical-requirements/service-overview.md | TBD | ➡️ Local → Confluence | MVP vs Production |
| | Section 2: Requirements | technical-requirements/requirements.md | TBD | ➡️ Local → Confluence | Technical reqs |
| | Section 3: Assumptions, Risks, Decisions | technical-requirements/architecture-decisions.md | TBD | ➡️ Local → Confluence | Decision log |
| | Section 4: Business Architecture | technical-requirements/business-architecture.md | TBD | ➡️ Local → Confluence | Integrations |
| | Section 5: Application Architecture | technical-requirements/application-architecture.md | TBD | ➡️ Local → Confluence | Frontend/Backend |
| | Section 6: Data Architecture | technical-requirements/data-architecture.md | TBD | ➡️ Local → Confluence | Data flows |
| | Section 7: Infrastructure Architecture | technical-requirements/infrastructure-architecture.md | TBD | ➡️ Local → Confluence | GCP specs |
| | Section 8: Security Architecture | technical-requirements/security-architecture.md | TBD | ➡️ Local → Confluence | Security patterns |
| | Section 9: Reference Architecture | technical-requirements/reference-architecture.md | TBD | ➡️ Local → Confluence | Diagrams |
| | Detailed Technical Specifications | technical-requirements/detailed-specs.md | TBD | ➡️ Local → Confluence | Full specs |
| | Decision Log | technical-requirements/decision-log.md | TBD | ➡️ Local → Confluence | Tracked decisions |

---

## Sync Directions

### ➡️ Local → Confluence (Primary Flow)
- **Use Case:** Local .md files are the **source of truth**
- **Process:** Update Confluence pages from local markdown
- **Tools:** `mcp__MCP_DOCKER__confluence_update_page`
- **Frequency:** On-demand when local files change

### ⬅️ Confluence → Local (Feedback Flow)
- **Use Case:** Stakeholder comments and feedback in Confluence
- **Process:** Pull comments and updates from Confluence
- **Tools:** `mcp__MCP_DOCKER__confluence_get_comments`
- **Frequency:** Daily review of Confluence changes

### ↔️ Bi-directional (Collaboration)
- **Use Case:** Active collaboration requiring merge
- **Process:** Manual merge with conflict resolution
- **Tools:** Git + Confluence API
- **Frequency:** During active editing sessions

---

## Content Transformation Rules

### Markdown → Confluence

1. **Frontmatter Handling:**
   - Strip YAML frontmatter before uploading
   - Store metadata in Confluence page properties
   - Preserve confluence_page_id for updates

2. **Badge Conversion:**
   - `🟢 MVP` → Confluence status macro (green)
   - `🔵 POST-MVP` → Confluence status macro (blue)
   - `🟡 BOTH` → Confluence status macro (yellow)
   - `🔴 DECISION NEEDED` → Confluence status macro (red)

3. **Cross-References:**
   - Local markdown links → Confluence page links
   - Example: `[Section 6.2](link)` → `[Section 6.2|HSBCHKCP:page-id]`

4. **Tables:**
   - Markdown tables → Confluence table macros
   - Preserve column alignment and formatting

5. **Code Blocks:**
   - Markdown code fences → Confluence code macros
   - Preserve language syntax highlighting

### Confluence → Markdown

1. **HTML to Markdown:**
   - Confluence storage format (HTML) → Clean markdown
   - Preserve structure and formatting
   - Convert macros to equivalent markdown

2. **Comments Extraction:**
   - Inline comments → Markdown blockquotes
   - Page comments → Separate comments file

3. **Attachments:**
   - Download attachments to local `attachments/` folder
   - Update markdown links to local files

---

## Conflict Resolution Strategy

### Conflict Types

| Conflict Type | Resolution Strategy | Owner |
|---------------|---------------------|-------|
| **Content Divergence** | Local .md is source of truth; Confluence feedback reviewed manually | Project Lead |
| **Simultaneous Edits** | Use version control; Confluence wins for comments, local wins for content | Merger |
| **Deleted Content** | Flag for manual review; never auto-delete | Project Lead |
| **New Pages** | Create corresponding .md file with frontmatter | Developer |

### Conflict Resolution Workflow

1. **Detect Conflict:**
   - Compare `last_synced` timestamp with Confluence `version`
   - Check for local git commits after last sync

2. **Review Changes:**
   - Use `git diff` for local changes
   - Use Confluence version history for remote changes
   - Extract comments from Confluence

3. **Manual Merge:**
   - Merge content changes manually in local .md
   - Document resolution in CONFLICTS_LOG.md
   - Update frontmatter with new sync timestamp

4. **Push Resolution:**
   - Commit merged .md to git
   - Update Confluence page with merged content
   - Mark conflict as resolved in log

---

## Mapping Gaps

### Content in Local Files NOT in Confluence

| Local Content | Reason | Action Required |
|---------------|--------|-----------------|
| `technology-requirements-mvp-to-production.md` sections | New detailed technical specs | Create new Confluence pages in Technical Requirements folder |
| Decision Log (detailed) | Comprehensive tracking | Create `technical-requirements/decision-log.md` page |
| MVP Scope Definition | Authoritative scope doc | Already in business requirements; may need cross-ref page |

### Content in Confluence NOT in Local Files

| Confluence Content | Page ID | Reason | Action Required |
|-------------------|---------|--------|-----------------|
| Templates folder | 5373980 | Project templates | Low priority; keep in Confluence only |
| Template - Project plan | 4587838 | Atlassian template | Keep in Confluence only |
| Template - Decision documentation | 4587850 | Atlassian template | Keep in Confluence only |
| Template - Meeting notes | 4587862 | Atlassian template | Keep in Confluence only |

---

## Next Steps

1. **Complete Initial Sync:**
   - [ ] Finish pulling all Confluence pages to local
   - [ ] Create missing Confluence pages for technical requirements
   - [ ] Establish baseline sync timestamps

2. **Set Up Automation:**
   - [ ] Create sync scripts (Python + MCP tools)
   - [ ] Set up git pre-commit hooks for validation
   - [ ] Configure daily Confluence comment check

3. **Document Workflow:**
   - [ ] Create developer guide for sync process
   - [ ] Train team on conflict resolution
   - [ ] Establish review cadence (weekly)

---

**Related Documents:**
- CONFLICTS_LOG.md - Track all conflicts and resolutions
- SYNC_STRATEGY.md - Detailed sync procedures
- CONFLUENCE_SPACE_INVENTORY.md - Complete page listing
