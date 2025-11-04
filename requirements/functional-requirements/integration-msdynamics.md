---
# Document Metadata
title: "Functional Requirement: MS Dynamics CRM Integration"
status: draft
version: 1.0
author: Project Team
created: 2025-10-23
last_updated: 2025-10-23
reviewers:
  - Wilson C W TAI (Lead Solution Architect)
  - Jason Morrissey (Initiative Lead)
  - HSBC CRM Team
  - HSBC Sales Team
related_docs:
  - requirements/business-requirements/client-portal-mvp.md
  - requirements/business-requirements/user-personas-am.md
  - requirements/business-requirements/GAP-ANALYSIS.md
  - requirements/functional-requirements/integration-clearwater.md
  - requirements/functional-requirements/integration-appian.md
  - requirements/functional-requirements/integration-seismic.md
  - requirements/functional-requirements/integration-qlik-sense.md

# Integration Metadata
integration:
  system_name: "Microsoft Dynamics 365 CRM"
  vendor: "Microsoft Corporation"
  purpose: "Customer relationship management, sales pipeline, billing"
  criticality: "Low - Post-MVP Enhancement"
  integration_type: "API (Read-Only for MVP, Bidirectional Post-MVP)"
  data_flow: "Primarily Read (Portal reads from Dynamics)"
  mvp_priority: "Post-MVP (H1 2026)"
---

# Functional Requirement: MS Dynamics CRM Integration

## Executive Summary

### Purpose
This document defines the functional requirements for integrating Microsoft Dynamics 365 CRM with the HSBC Asset Management Client Portal. MS Dynamics serves as the system of record for client data, sales pipeline, billing information, and relationship history. Integration enables portal to display unified client profiles by combining CRM data with investment data from Clearwater and operational data from Appian.

### Integration Overview

**System:** Microsoft Dynamics 365 CRM
**Primary Function:** Client master data, sales pipeline, billing, relationship management
**Integration Type:** API (Read-Only for MVP, Bidirectional Post-MVP)
**MVP Criticality:** Low - Deferred to Post-MVP (H1 2026)
**Expected Delivery:** Post-MVP Phase (H1 2026)

**Key Capabilities Exposed:**
- Client master data (name, address, contacts, legal entity info)
- Client contacts and relationships (key personnel, org hierarchy)
- Sales pipeline and opportunities (prospects, proposals, won/lost deals)
- Billing and fee data (fee schedules, invoices, payments)
- Client segmentation and classification (tier, region, industry)
- Client interaction history (meetings, calls, emails - CRM activity log)

### Integration Architecture Decision

**Recommendation:** Defer MS Dynamics integration to **Post-MVP (H1 2026)**

**Rationale:**
1. **MVP Focus:** Portal MVP prioritizes investment operations (Clearwater performance, Appian workflows, document access)
2. **CRM Data Stability:** Client master data changes infrequently (monthly updates sufficient for MVP)
3. **Manual Workaround Available:** Client data can be manually entered in portal database for MVP, synced periodically from Dynamics exports
4. **Post-MVP Value:** CRM integration provides high value post-MVP for unified 360° client view, sales pipeline visibility, and billing transparency

**MVP Approach (Q4 2025):**
- **No live API integration** - Client data manually loaded into portal database from Dynamics CSV exports (monthly)
- Client Relations team enters new client data directly in portal
- Periodic reconciliation with Dynamics (manual process)

**Post-MVP Approach (H1 2026):**
- **Live API integration** - Portal reads client data, contacts, opportunities, billing from Dynamics via REST API
- **Nightly synchronization** - Portal caches Dynamics data for performance, refreshes nightly
- **Bidirectional sync (optional)** - Portal writes client interaction data back to Dynamics (meeting notes, document shares)

---

## Business Context

### Current State (Pre-Portal)

**How client data is managed today:**

1. **MS Dynamics as System of Record**
   - All client master data maintained in Dynamics
   - Sales team manages opportunities and pipeline in Dynamics
   - Finance team manages billing, invoicing, fee schedules in Dynamics
   - Client Relations logs activities (meetings, calls) in Dynamics

2. **Fragmented Client View**
   - Client data in Dynamics (CRM)
   - Investment data in Clearwater (performance, holdings)
   - Operational data in Appian (mandate onboarding)
   - Documents in Seismic (marketing materials)
   - No unified 360° client view

3. **Manual Data Entry Duplication**
   - New client onboarded in Dynamics
   - Client data manually re-entered in Clearwater (for performance tracking)
   - Client data manually re-entered in Appian (for onboarding workflow)
   - Risk of data inconsistencies (typos, outdated info)

4. **Limited Sales Visibility for Operations**
   - Client Relations team doesn't have visibility into sales pipeline
   - Cannot see which prospects are close to becoming clients
   - Difficult to coordinate between sales and operations teams

### Pain Points

**For Client Relations Managers:**
- Must switch between portal (investment data) and Dynamics (client data) to answer client questions
- Cannot see complete client profile in one place
- Billing questions require navigating to Dynamics separately

**For Sales Team:**
- Sales pipeline in Dynamics not visible to operations team
- When opportunity converts to client, manual handoff to operations
- No visibility into how new clients are onboarded (Appian workflows)

**For Operations Team:**
- New client data must be manually entered into multiple systems
- Risk of data inconsistencies between systems
- Time-consuming reconciliation processes

**For Clients:**
- No visibility into their billing/invoicing in portal
- Must request invoices via email from Finance team

### Desired Future State (Post-MVP with Integration)

**Unified 360° Client View:**
- Portal displays complete client profile combining:
  - CRM data from Dynamics (contacts, classification, billing)
  - Investment data from Clearwater (AUM, performance)
  - Operational data from Appian (mandate status)
  - Documents from Seismic (shared materials)
- Single source of truth for client information

**Automated Data Synchronization:**
- New client created in Dynamics → Automatically appears in portal
- Client contact updated in Dynamics → Portal updated overnight
- Billing data from Dynamics → Displayed in portal for transparency

**Sales Pipeline Visibility:**
- Operations team can see upcoming clients (opportunities in late stages)
- Proactive preparation for onboarding (Appian workflows ready before client closes)
- Improved coordination between sales and operations

**Self-Service Client Billing:**
- Clients can view invoices and payment history in portal
- Download invoice PDFs
- Transparency into fee calculations

---

## Integration Architecture Decision

### Recommended Approach: Deferred API Integration (Post-MVP)

**MVP Workaround (Q4 2025):**

Client data managed via **manual data entry + periodic exports**:

1. **Initial Data Load:**
   - Export client master data from Dynamics (CSV: Client ID, Name, Address, Contacts, Tier, Region)
   - Import into portal database (one-time migration)
   - Portal database becomes cache of Dynamics data

2. **New Client Process (MVP):**
   - Sales team closes new client in Dynamics
   - Sales team notifies Client Relations via email
   - Client Relations enters new client in portal manually
   - Periodic reconciliation (monthly) to ensure consistency

3. **Data Updates (MVP):**
   - Client data changes in Dynamics (e.g., contact updated)
   - Monthly CSV export from Dynamics
   - Portal admin imports CSV to update portal database

**Limitations of MVP Approach:**
- Data may be stale (up to 30 days)
- Manual entry prone to errors
- No real-time sales pipeline visibility

**Post-MVP API Integration (H1 2026):**

**Phase 1 - Read-Only API (Month 4-5 post-MVP):**

1. **Client Master Data Sync:**
   - Nightly batch job queries Dynamics API for client data
   - Portal caches Dynamics data in local database
   - Fast portal performance (reads from cache, not live API)

2. **Incremental Updates:**
   - Dynamics API supports "modified since" queries
   - Portal queries only clients updated since last sync
   - Efficient synchronization (only changed records)

3. **API Endpoints Used:**
   - `GET /api/data/v9.2/accounts` - Retrieve client accounts
   - `GET /api/data/v9.2/contacts` - Retrieve client contacts
   - `GET /api/data/v9.2/opportunities` - Retrieve sales opportunities
   - `GET /api/data/v9.2/invoices` - Retrieve billing/invoices

**Phase 2 - Bidirectional Sync (Month 6 post-MVP, Optional):**

4. **Portal Writes to Dynamics (Optional):**
   - Client interaction logged in portal (meeting notes, document shares)
   - Portal pushes activity data to Dynamics via API
   - Dynamics becomes complete audit trail

5. **API Endpoints Used:**
   - `POST /api/data/v9.2/annotations` - Create notes/attachments in Dynamics

---

## Use Cases

### Use Case 1: View Unified Client Profile

**Actor:** Michelle Lee (Client Relations Manager)
**Goal:** View complete client profile combining CRM data (from Dynamics), investment data (from Clearwater), and operational data (from Appian)
**Frequency:** Multiple times daily
**Priority:** High

**Preconditions:**
- Post-MVP: MS Dynamics API integration operational
- Michelle is authenticated in portal
- Client data synced from Dynamics overnight

**Main Flow:**

1. **Navigate to Client Profile**
   - Michelle navigates to Portal → Clients → "ABC Corporation"
   - Portal displays client profile page

2. **View Client Overview (CRM Data from Dynamics):**
   - **Client Name:** ABC Corporation
   - **Legal Entity:** ABC Corp Limited (Hong Kong)
   - **Client Tier:** Tier 1 (Strategic)
   - **Industry:** Technology
   - **Region:** APAC
   - **Relationship Manager:** Michelle Lee
   - **Client Since:** 2020-03-15

3. **View Key Contacts (from Dynamics):**
   - Primary Contact: John Smith (CFO) - john.smith@abc.com - +852-1234-5678
   - Secondary Contact: Jane Doe (Treasurer) - jane.doe@abc.com - +852-1234-5679

4. **View Investment Summary (from Clearwater):**
   - Total AUM: HKD 1.2B
   - Active Mandates: 2 (APAC Equities, Global Fixed Income)
   - YTD Performance: +8.2% (APAC Equities), +4.1% (Fixed Income)

5. **View Operational Status (from Appian):**
   - Mandates in Onboarding: 1 (EMEA Bonds - 60% complete)
   - Recent Workflows: Mandate onboarding for EMEA Bonds (started 2025-10-01)

6. **View Billing Summary (from Dynamics):**
   - Quarterly Management Fee: HKD 1.2M
   - Last Invoice: INV-2025-Q3 - HKD 1.2M (Paid 2025-10-10)
   - Next Invoice Due: 2026-01-15

7. **View Recent Activity (from Dynamics):**
   - 2025-10-20: Client meeting - Q3 Performance Review (Michelle Lee)
   - 2025-10-15: Email sent - APAC Equity Outlook (Michelle Lee)
   - 2025-10-01: Mandate onboarding initiated - EMEA Bonds (Michelle Lee)

**Acceptance Criteria:**
- [ ] Client profile page displays CRM data from Dynamics (client name, tier, industry, contacts)
- [ ] Investment summary combines Clearwater data (AUM, mandates, performance)
- [ ] Operational status shows Appian workflow data
- [ ] Billing summary displays Dynamics invoice data
- [ ] Recent activity log shows Dynamics CRM activities
- [ ] Data refreshed nightly (staleness indicator shows "Last updated: Oct 23, 2am")

---

### Use Case 2: View Sales Pipeline (Operations Visibility)

**Actor:** David Wong (Operations Manager)
**Goal:** View sales pipeline to prepare for upcoming client onboardings
**Frequency:** Weekly
**Priority:** Medium

**Preconditions:**
- Post-MVP: MS Dynamics API integration operational
- David has permission to view sales pipeline (typically restricted to sales team)
- Opportunity data synced from Dynamics overnight

**Main Flow:**

1. **Navigate to Sales Pipeline**
   - David navigates to Portal → Admin → "Sales Pipeline"
   - Portal displays sales opportunity list

2. **View Opportunities by Stage:**
   - **Qualified Lead:** 15 opportunities
   - **Proposal Submitted:** 8 opportunities
   - **Negotiation:** 5 opportunities
   - **Won:** 2 opportunities (this month)
   - **Lost:** 1 opportunity (this month)

3. **Filter to Late-Stage Opportunities:**
   - David clicks filter: "Stage: Negotiation"
   - Portal displays 5 opportunities close to closing

4. **View Opportunity Details:**
   - Opportunity Name: "XYZ Ltd - Global Equity Mandate"
   - Expected Close Date: 2025-11-15
   - Estimated AUM: HKD 800M
   - Probability: 80%
   - Account Executive: Sarah Chen (Sales)

5. **Identify Onboarding Preparation Needs:**
   - David notes: 2 opportunities likely to close next month
   - David proactively prepares:
     - Appian onboarding workflows ready
     - Clearwater account setup planned
     - Operations team resources allocated

**Acceptance Criteria:**
- [ ] Sales pipeline page displays Dynamics opportunities
- [ ] Opportunities grouped by stage (Lead, Proposal, Negotiation, Won, Lost)
- [ ] Filter by stage, probability, expected close date
- [ ] Opportunity details show estimated AUM, close date, probability
- [ ] Operations team can prepare proactively for upcoming clients

---

### Use Case 3: Client Self-Service Billing Access

**Actor:** John Smith (Client - ABC Corporation)
**Goal:** View invoices and payment history without emailing Finance team
**Frequency:** Quarterly (after invoice issued)
**Priority:** Medium

**Preconditions:**
- Post-MVP: MS Dynamics API integration operational
- John is authenticated in portal with "Client" role
- Invoice data synced from Dynamics overnight

**Main Flow:**

1. **Navigate to Billing**
   - John navigates to Portal → "Billing" tab
   - Portal displays billing summary

2. **View Current Period Invoice:**
   - **Invoice Number:** INV-2025-Q3
   - **Invoice Date:** 2025-10-01
   - **Amount:** HKD 1.2M
   - **Status:** Paid (2025-10-10)
   - **Fee Type:** Quarterly Management Fee (0.40% of AUM)

3. **View Invoice Breakdown:**
   - APAC Equities Mandate: HKD 800K (0.40% of HKD 800M AUM)
   - Global Fixed Income Mandate: HKD 400K (0.40% of HKD 400M AUM)

4. **Download Invoice PDF:**
   - John clicks "Download PDF" button
   - Portal retrieves invoice PDF from Dynamics
   - Browser downloads: "HSBC_Invoice_INV-2025-Q3.pdf"

5. **View Payment History:**
   - Q3 2025: HKD 1.2M (Paid 2025-10-10)
   - Q2 2025: HKD 1.1M (Paid 2025-07-10)
   - Q1 2025: HKD 1.0M (Paid 2025-04-10)

**Acceptance Criteria:**
- [ ] Billing page displays Dynamics invoice data
- [ ] Current invoice shows amount, date, status, breakdown
- [ ] "Download PDF" retrieves invoice from Dynamics
- [ ] Payment history displays past invoices with paid dates
- [ ] Clients can access billing self-service (no Finance email needed)

---

### Use Case 4: Automated Client Data Synchronization (Nightly Batch)

**Actor:** System (Automated)
**Goal:** Synchronize client data from MS Dynamics to portal database overnight
**Frequency:** Nightly (2am HKT)
**Priority:** High

**Preconditions:**
- Post-MVP: MS Dynamics API integration operational
- Portal has service account credentials for Dynamics API
- Portal database ready to receive updates

**Main Flow:**

1. **Batch Job Triggered:**
   - Portal cron job triggers at 2:00 AM HKT
   - Job: `sync-dynamics-clients`

2. **Query Dynamics API for Updated Clients:**
   - Portal calls Dynamics API:
     ```http
     GET https://hsbc.crm.dynamics.com/api/data/v9.2/accounts?$filter=modifiedon gt 2025-10-22T02:00:00Z&$select=accountid,name,address1_line1,address1_city,industrycode,customertypecode
     ```
   - Query retrieves only clients modified since last sync (incremental update)

3. **Process API Response:**
   - Dynamics returns 5 updated clients (modified yesterday)
   - Portal parses JSON response

4. **Update Portal Database:**
   - For each client:
     - Check if client exists in portal database (by Dynamics accountid)
     - If exists: Update record
     - If not exists: Insert new record
   - Portal updates: Name, Address, Industry, Tier, Last Modified

5. **Sync Client Contacts:**
   - Portal calls Dynamics API:
     ```http
     GET https://hsbc.crm.dynamics.com/api/data/v9.2/contacts?$filter=_parentcustomerid_value eq '{accountid}'
     ```
   - Portal retrieves contacts for updated clients
   - Portal updates contact records in database

6. **Sync Opportunities (Optional):**
   - Portal calls Dynamics API:
     ```http
     GET https://hsbc.crm.dynamics.com/api/data/v9.2/opportunities?$filter=modifiedon gt 2025-10-22T02:00:00Z
     ```
   - Portal updates sales pipeline cache

7. **Sync Invoices:**
   - Portal calls Dynamics API:
     ```http
     GET https://hsbc.crm.dynamics.com/api/data/v9.2/invoices?$filter=modifiedon gt 2025-10-22T02:00:00Z
     ```
   - Portal updates billing data cache

8. **Log Sync Results:**
   - Sync completed: 5 clients updated, 2 new contacts added, 3 invoices synced
   - Duration: 45 seconds
   - Next sync: 2025-10-24 02:00:00

9. **Handle Errors:**
   - If API timeout: Retry 3 times with exponential backoff
   - If authentication failure: Send alert to IT team
   - If sync fails: Keep existing cached data (stale but functional)

**Acceptance Criteria:**
- [ ] Nightly batch job queries Dynamics API for updated data
- [ ] Incremental sync (only modified records) for efficiency
- [ ] Portal database updated with client, contact, invoice data
- [ ] Sync logs record results (records updated, duration, errors)
- [ ] Error handling with retry logic and alerts

---

### Use Case 5: Manually Trigger Data Sync (Admin)

**Actor:** IT Support / Portal Admin
**Goal:** Manually trigger Dynamics data synchronization outside of nightly schedule
**Frequency:** Ad-hoc (when urgent data update needed)
**Priority:** Low

**Preconditions:**
- Post-MVP: MS Dynamics API integration operational
- Admin is authenticated in portal with "Admin" role

**Main Flow:**

1. **Navigate to Admin Interface:**
   - Admin navigates to Portal → Admin → Integrations → "MS Dynamics"

2. **View Sync Status:**
   - Last Sync: 2025-10-23 02:00:00
   - Status: Success
   - Records Updated: 5 clients, 2 contacts, 3 invoices
   - Next Scheduled Sync: 2025-10-24 02:00:00

3. **Trigger Manual Sync:**
   - Admin clicks "Sync Now" button
   - Portal displays confirmation: "Sync will run immediately. This may take 1-2 minutes."
   - Admin clicks "Confirm"

4. **Sync Executes:**
   - Portal triggers same batch job as nightly sync
   - Admin sees progress indicator: "Syncing... 60% complete"

5. **Sync Completes:**
   - Portal displays success message: "✅ Sync completed. 12 clients updated, 5 new contacts added."
   - Sync status updated

**Acceptance Criteria:**
- [ ] Admin interface displays last sync status and timestamp
- [ ] "Sync Now" button triggers immediate synchronization
- [ ] Progress indicator shows sync running
- [ ] Success message displays results (records updated)

---

## Integration Method

### Post-MVP Implementation: REST API Integration

#### Architecture Overview

```
┌─────────────────┐                              ┌─────────────────┐
│                 │   Nightly: 2am HKT           │                 │
│  MS Dynamics    │   GET /api/data/v9.2/...    │  Client Portal  │
│      CRM        │<─────────────────────────────│   (Backend)     │
│                 │                               │                 │
│ hsbc.crm        │   Response: JSON             │                 │
│ .dynamics.com   │──────────────────────────────>│                 │
└─────────────────┘                               └─────────────────┘
       │                                                 │
       │ System of Record                               │ Cache
       ▼                                                 ▼
┌─────────────────┐                              ┌─────────────────┐
│ Dynamics DB     │                              │ Portal Database │
│ (Client Data)   │                              │ (Cached Data)   │
└─────────────────┘                              └─────────────────┘
```

#### API Endpoints Used

**Microsoft Dynamics 365 Web API v9.2:**

| Endpoint | Method | Purpose | Frequency |
|----------|--------|---------|-----------|
| `/api/data/v9.2/accounts` | GET | Retrieve client accounts (master data) | Nightly |
| `/api/data/v9.2/contacts` | GET | Retrieve client contacts | Nightly |
| `/api/data/v9.2/opportunities` | GET | Retrieve sales pipeline opportunities | Nightly |
| `/api/data/v9.2/invoices` | GET | Retrieve billing/invoices | Nightly |
| `/api/data/v9.2/annotations` | POST | Create notes/attachments (bidirectional) | On-demand (optional) |

**Authentication:** OAuth 2.0 (Azure AD service principal)

**Example API Request:**
```http
GET https://hsbc.crm.dynamics.com/api/data/v9.2/accounts?$filter=modifiedon gt 2025-10-22T02:00:00Z&$select=accountid,name,address1_line1,address1_city,industrycode,customertypecode,hsbc_tier,hsbc_relationshipmanager
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
Accept: application/json
OData-MaxVersion: 4.0
OData-Version: 4.0
```

**Example API Response:**
```json
{
  "@odata.context": "https://hsbc.crm.dynamics.com/api/data/v9.2/$metadata#accounts",
  "value": [
    {
      "accountid": "12345678-1234-1234-1234-123456789012",
      "name": "ABC Corporation",
      "address1_line1": "123 Queen's Road Central",
      "address1_city": "Hong Kong",
      "industrycode": 6, // Technology
      "customertypecode": 1, // Institutional
      "hsbc_tier": 1, // Tier 1 (Strategic)
      "hsbc_relationshipmanager": "michelle.lee@hsbc.com",
      "modifiedon": "2025-10-23T10:30:00Z"
    }
  ]
}
```

---

## Data Requirements

### Client Data Cached in Portal

| Data Field | Data Type | Update Frequency | Retention | Source | Priority |
|------------|-----------|------------------|-----------|--------|----------|
| Client ID (Dynamics) | UUID | Once (creation) | Permanent | Dynamics API | Critical |
| Client Name | String | Nightly | Permanent | Dynamics API | Critical |
| Legal Entity | String | Nightly | Permanent | Dynamics API | High |
| Address | String | Nightly | Permanent | Dynamics API | High |
| Client Tier | Enum | Nightly | Permanent | Dynamics API | High |
| Industry | Enum | Nightly | Permanent | Dynamics API | Medium |
| Region | Enum | Nightly | Permanent | Dynamics API | High |
| Relationship Manager | String | Nightly | Permanent | Dynamics API | High |
| Client Since | Date | Once (creation) | Permanent | Dynamics API | Medium |
| Primary Contact | JSON | Nightly | Permanent | Dynamics API | Critical |
| Secondary Contacts | JSON Array | Nightly | Permanent | Dynamics API | High |
| Billing Info | JSON | Nightly | Permanent | Dynamics API | High |
| Invoices | JSON Array | Nightly | Permanent | Dynamics API | Medium |

**Retention Policy:**
- **Active Clients:** Cached indefinitely (updated nightly)
- **Inactive Clients:** Retained for 7 years (compliance)
- **Sync Logs:** Retained for 90 days (troubleshooting)

---

## Open Questions

### Critical (Required for Post-MVP Planning)

#### 1. Dynamics API Access

**Question:** Does HSBC portal project have access to Dynamics 365 Web API (OData v4)?

**Context:** Integration depends on API availability. Some organizations restrict API access to specific applications.

**Impact:**
- If **Yes**: Can proceed with API integration post-MVP
- If **No**: Must use CSV exports (manual process)

**Owner:** HSBC IT / CRM Team
**Decision Needed By:** Month 3 post-MVP

---

#### 2. Service Principal Credentials

**Question:** Can portal obtain Azure AD service principal for Dynamics API authentication?

**Context:** API requires OAuth 2.0 authentication with Azure AD service principal.

**Impact:** Cannot integrate without credentials.

**Owner:** HSBC IT Security / Azure AD Admin
**Decision Needed By:** Month 3 post-MVP

---

#### 3. Data Model Customization

**Question:** What custom fields exist in HSBC's Dynamics instance (e.g., hsbc_tier, hsbc_relationshipmanager)?

**Context:** Dynamics field names must be known to query API correctly.

**Impact:** Affects API query construction and data mapping.

**Owner:** HSBC CRM Team / Dynamics Admin
**Decision Needed By:** Month 4 post-MVP

---

#### 4. Rate Limits

**Question:** What are Dynamics API rate limits (requests per minute, daily quotas)?

**Context:** Nightly batch sync must respect rate limits to avoid throttling.

**Impact:** Affects sync job design (batch size, pagination).

**Owner:** HSBC IT / Dynamics Admin
**Decision Needed By:** Month 4 post-MVP

---

### Important (Required for Detailed Design)

#### 5. Invoice PDF Storage

**Question:** Are invoice PDFs stored in Dynamics as attachments (annotations entity)?

**Context:** Portal needs to retrieve invoice PDFs for client download.

**Impact:** Affects invoice download implementation.

**Owner:** HSBC Finance Team / CRM Team
**Decision Needed By:** Month 5 post-MVP

---

#### 6. Bidirectional Sync Scope

**Question:** Should portal write data back to Dynamics (meeting notes, document shares)?

**Context:** Bidirectional sync keeps Dynamics as complete audit trail but adds complexity.

**Impact:** Affects scope and effort (read-only vs bidirectional).

**Owner:** HSBC Product Team / CRM Team
**Decision Needed By:** Month 5 post-MVP

---

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| **Dynamics API not available** | Low | High | Confirm API access in Month 3 post-MVP. If unavailable, continue manual CSV exports. |
| **API rate limits too restrictive** | Medium | Medium | Design nightly batch with pagination and throttling. Sync incrementally (only changed records). |
| **Custom field names unknown** | Medium | Medium | Work with CRM team to document Dynamics schema. Test API queries in sandbox. |
| **Data synchronization errors** | Medium | Medium | Implement robust error handling, logging, and alerts. Maintain stale data as fallback. |
| **Stale data in portal** | Low | Low | Display staleness indicator ("Last updated: Oct 23, 2am"). Provide manual sync option for admins. |

---

## Success Criteria (Post-MVP)

**Functional Success:**
- [ ] Portal displays unified client profile combining Dynamics (CRM), Clearwater (investment), Appian (operations)
- [ ] Nightly batch sync successfully updates client data from Dynamics
- [ ] Sales pipeline visibility allows operations team to prepare for upcoming clients
- [ ] Client self-service billing displays invoices from Dynamics
- [ ] Sync logs provide audit trail and troubleshooting data

**Performance Success:**
- [ ] Nightly sync completes within 5 minutes (for 500 clients)
- [ ] Client profile page loads within 2 seconds (reads from cached Dynamics data)

**Reliability Success:**
- [ ] Sync success rate > 99% (nightly job)
- [ ] Data synchronization accuracy > 99.9% (cached data matches Dynamics)

---

## Next Steps (Post-MVP)

### Month 3 Post-MVP

1. **Confirm Dynamics API Access**
   - **Owner:** Wilson TAI / HSBC IT
   - **Deliverable:** API access confirmed, service principal credentials obtained

2. **Document Dynamics Schema**
   - **Owner:** HSBC CRM Team
   - **Deliverable:** List of Dynamics entities, fields, custom fields used by portal

### Month 4 Post-MVP

3. **Design Sync Architecture**
   - **Owner:** Technical Lead
   - **Deliverable:** Technical design for nightly batch sync, incremental updates, error handling

4. **Develop API Client**
   - **Owner:** Backend Developer
   - **Deliverable:** Dynamics API wrapper with authentication, query, pagination

### Month 5 Post-MVP

5. **Implement Sync Job**
   - **Owner:** Backend Developer
   - **Deliverable:** Nightly batch job syncs clients, contacts, opportunities, invoices

6. **Integration Testing**
   - **Owner:** QA Team
   - **Deliverable:** Test sync job with realistic data volumes, error scenarios

### Month 6 Post-MVP

7. **Production Deployment**
   - **Owner:** DevOps Team
   - **Deliverable:** Sync job running in production, client profiles display Dynamics data

8. **User Training**
   - **Owner:** Training Team
   - **Deliverable:** Training on unified client profiles, sales pipeline visibility

---

**END OF DOCUMENT**

**Document Status:** Draft v1.0 - Ready for stakeholder review

**Next Review:** Month 3 post-MVP (when Post-MVP roadmap planning begins)

**Sign-Off Required From:**
- Wilson C W TAI (Lead Solution Architect)
- HSBC CRM Team Lead
- HSBC Finance Team (Billing)
- HSBC Sales Team (Pipeline Visibility)
