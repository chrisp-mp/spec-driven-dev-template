# Conflicts and Gaps Log

**Purpose:** Track content conflicts, gaps, and resolution decisions between local files and Confluence

**Last Updated:** 2025-10-26

---

## Active Conflicts

*No active conflicts at this time. Initial sync in progress.*

---

## Resolved Conflicts

*No resolved conflicts yet. This section will track historical resolutions.*

---

## Content Gaps Identified

### Gap 1: Technical Requirements Not in Confluence

**Type:** Missing Content (Local → Confluence)

**Description:**
- `technology-requirements-mvp-to-production.md` contains detailed technical specifications (1,724 lines)
- Confluence "Technical Requirements" folder (ID: 5308451) currently empty
- This is comprehensive technical architecture documentation

**Impact:** High - Technical team cannot collaborate in Confluence on architecture decisions

**Recommendation:** Create structured Confluence pages under Technical Requirements folder

**Proposed Structure:**
```
technical-requirements/
├── README.md (folder home - overview)
├── 01-service-overview.md
├── 02-technical-requirements-summary.md
├── 03-assumptions-risks-decisions.md
├── 04-business-architecture.md
├── 05-application-architecture.md
├── 06-data-architecture.md
├── 07-infrastructure-architecture.md
├── 08-security-architecture.md
├── 09-reference-architecture.md
├── detailed-technical-specifications.md
└── decision-log.md
```

**Status:** ⏳ Pending Decision

**Owner:** Wilson TAI / Project Lead

**Next Steps:**
1. Confirm Confluence page structure with stakeholders
2. Split technology-requirements-mvp-to-production.md into logical pages
3. Create pages in Confluence
4. Establish bi-directional sync

---

### Gap 2: Persona Detail Levels Differ

**Type:** Content Divergence

**Description:**
- Local: `business-requirements/client-portal-mvp.md` has summary personas (5 personas)
- Local: Separate detailed persona documents exist (user-personas-am.md, user-personas-life.md, user-personas-wpb.md)
- Confluence: Single "User Personas" page (ID: 4522344) with moderate detail

**Impact:** Medium - Detailed persona research not available in Confluence

**Recommendation:** Keep summary in Confluence, link to detailed local documents

**Proposed Solution:**
- Confluence page: High-level persona summaries (current state)
- Local .md files: Detailed persona research, user journeys, validation plans
- Add note in Confluence linking to GitHub for full persona documentation

**Status:** ⏳ Pending Decision

**Owner:** Marvis Lau

**Next Steps:**
1. Review Confluence page content
2. Decide if detailed personas should be in Confluence or remain local-only
3. Add cross-reference if keeping split

---

### Gap 3: Decision Log Format Differences

**Type:** Structural Divergence

**Description:**
- Local: `technology-requirements-mvp-to-production.md` has comprehensive Decision Log with 10 decisions + 5 conflict resolutions
- Confluence: No dedicated Decision Log page; Template available (ID: 4587850)
- Decision tracking scattered across Requirements pages

**Impact:** High - Decision tracking and approval workflow unclear

**Recommendation:** Create dedicated Decision Log page in Confluence

**Proposed Solution:**
- Create new Confluence page: "Architecture Decision Log" under Technical Requirements
- Sync from local Decision Log section
- Use Confluence decision macro for formal decisions
- Link to template for new decisions

**Status:** ⏳ Pending Decision

**Owner:** Wilson TAI

**Next Steps:**
1. Create Confluence page
2. Populate with current decisions from local doc
3. Establish decision approval workflow

---

### Gap 4: MVP Scope Definition Not in Confluence

**Type:** Missing Content (Local → Confluence)

**Description:**
- Local file: `requirements/mvp-scope-definition.md` (authoritative MVP scope)
- Not represented in Confluence space
- Critical document defining MVP vs Production approach

**Impact:** Medium - Stakeholders may not have clear MVP scope reference in Confluence

**Recommendation:** Create Confluence page or integrate into existing pages

**Proposed Solution:**
- **Option A:** Create new page "MVP Scope Definition" under Business Requirements
- **Option B:** Integrate scope into existing "Executive Summary" or "Requirements" pages
- **Option C:** Keep local-only and reference in Confluence pages

**Status:** ⏳ Pending Decision

**Owner:** Project Lead

**Next Steps:**
1. Decide on approach
2. If creating page, sync content from local file
3. Establish cross-references

---

### Gap 5: Templates in Confluence Not Needed Locally

**Type:** Content Scope

**Description:**
- Confluence has Templates folder (ID: 5373980) with 3 Atlassian templates
- Templates not relevant to local project documentation
- Templates are Confluence-specific features

**Impact:** Low - No impact on project documentation

**Recommendation:** Leave templates in Confluence only; do not sync locally

**Proposed Solution:**
- Exclude Templates folder from local sync
- Document in CONTENT_MAPPING.md as Confluence-only content
- No action required

**Status:** ✅ Resolved - Keep Confluence-only

**Owner:** N/A

---

## Gap Summary Dashboard

| Gap ID | Type | Impact | Status | Owner |
|--------|------|--------|--------|-------|
| GAP-001 | Missing Content | 🔴 High | ⏳ Pending | Wilson TAI |
| GAP-002 | Content Divergence | 🟡 Medium | ⏳ Pending | Marvis Lau |
| GAP-003 | Structural Divergence | 🔴 High | ⏳ Pending | Wilson TAI |
| GAP-004 | Missing Content | 🟡 Medium | ⏳ Pending | Project Lead |
| GAP-005 | Content Scope | 🟢 Low | ✅ Resolved | N/A |

---

## Conflict Resolution Templates

### Template: Content Conflict

```markdown
## Conflict: [Short Description]

**Conflict ID:** CONF-XXX
**Date Detected:** YYYY-MM-DD
**Detected By:** [Name]

**Type:** Content Divergence / Simultaneous Edit / Deleted Content / New Content

**Conflicting Versions:**
- **Local (.md):** [Description of local state]
- **Confluence:** [Description of Confluence state]

**Root Cause:**
[Why did this conflict occur?]

**Resolution Strategy:**
[How will this be resolved?]

**Merged Content:**
[Final resolved content or link to file]

**Resolved By:** [Name]
**Resolution Date:** YYYY-MM-DD
**Status:** ✅ Resolved / ⏳ Pending / 🔴 Blocked
```

### Template: Gap Identification

```markdown
## Gap: [Short Description]

**Gap ID:** GAP-XXX
**Date Identified:** YYYY-MM-DD
**Identified By:** [Name]

**Type:** Missing Content / Content Divergence / Structural Divergence / Content Scope

**Description:**
[What is the gap?]

**Impact:** High / Medium / Low
[What is the impact of this gap?]

**Recommendation:**
[Proposed solution]

**Status:** ⏳ Pending / ✅ Resolved / 🔴 Blocked
**Owner:** [Name]

**Next Steps:**
1. [Action item 1]
2. [Action item 2]
```

---

## Review Schedule

- **Daily:** Check for new Confluence comments that may indicate conflicts
- **Weekly:** Review gap status with project team
- **Bi-weekly:** Validate sync status and update this log
- **Monthly:** Executive review of unresolved conflicts/gaps

---

**Related Documents:**
- CONTENT_MAPPING.md - Content mapping strategy
- SYNC_STRATEGY.md - Sync procedures
- CONFLUENCE_SPACE_INVENTORY.md - Page inventory
