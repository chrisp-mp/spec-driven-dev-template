---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "06. Data Architecture"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
---

# 6. DATA ARCHITECTURE

**PDF Reference:** Section 6

## 6.1. Data Scope

**PDF Reference:** Section 6.1

**🟢 MVP Data Scope:**
- **Mock Data Only:** All portfolio, workflow, document data is simulated
- **Production-Ready:** User accounts, roles, permissions, audit logs
- **No Migration:** Data seeded via scripts, not migrated from legacy systems
- **Volume:** ~5-10 mock portfolios, 30-50 documents, 15-20 test users

**🔵 POST-MVP Data Scope:**
- **Live Data:** Real portfolio data from Clearwater
- **Historical Data:** 1-3 years of performance history
- **Documents:** Integration with Seismic CMS
- **Workflows:** Live Appian workflow data
- **Volume:** 100+ portfolios, 1000+ documents, 200+ users

**Data Domains:**

| Domain | 🟢 MVP Source | 🔵 Production Source | PDF Ref |
|--------|-------------|---------------------|---------|
| **Portfolio & Performance Data** | Mock PostgreSQL | Clearwater Analytics (daily ETL) | 6.1.1 |
| **Mandate Onboarding Workflows** | Mock PostgreSQL | Appian BPM (webhook + API) | 6.1.2 |
| **Documents & Metadata** | Mock GCS + PostgreSQL | Seismic CMS (API sync) | 6.1.3 |
| **Analytics & Dashboards** | Mock data → Chart.js OR Qlik sandbox | Qlik Sense (live connection) | 6.1.4 |
| **User & Access Data** | Production PostgreSQL | Same + HR system sync | 6.1.5 |
| **Audit Logs** | Production PostgreSQL | Same (no change) | 6.1.6 |

## 6.2. External Interfaces: Data Sourcing & Egress Design

**PDF Reference:** Section 6.2

### 6.2.1 Integration Architecture Summary

| System | Purpose | 🟢 MVP Approach | 🔵 POST-MVP Approach | PDF Ref |
|--------|---------|----------------|---------------------|---------|
| **Clearwater Analytics** | Portfolio data | Mock REST API | Live REST API + daily ETL (6:00 AM HKT) | 6.2.1 |
| **Appian BPM** | Workflows | Mock UI (React components) | Live webhook + REST API | 6.2.2 |
| **Seismic CMS** | Documents | Mock repository (GCS) | Live REST API (OAuth 2.0) | 6.2.3 |
| **Qlik Sense** | Analytics | Mock dashboards OR sandbox | Production embedding (iframe + JS API) | 6.2.4 |
| **MS Dynamics CRM** | Client data | OUT OF SCOPE | Live REST API + OAuth 2.0 | 6.2.5 |
| **MS Dynamics Finance** | Billing | OUT OF SCOPE | Live REST API + OAuth 2.0 | 6.2.6 |
| **HSBC SSO** | Authentication | **PRODUCTION-PATTERN** (temp creds) | Full enterprise SSO (SAML/OAuth) | 6.2.7 |
| **HSBC HR System** | User provisioning | Mock API (manual UI) | Live API or SFTP | 6.2.8 |

### 6.2.2 Mock Integration Specifications (🟢 MVP)

**Clearwater Analytics - Mock REST API**

```
Endpoints:
GET /api/mock/portfolios
GET /api/mock/portfolios/{id}/performance
GET /api/mock/portfolios/{id}/risk
GET /api/mock/portfolios/{id}/holdings
GET /api/mock/portfolios/{id}/history
```

**Mock Data Requirements** (from `mvp-scope-definition.md`):
- 5-10 sample mandates, AUM HKD 1M-100M
- Performance: YTD return, Sharpe ratio, alpha, beta, tracking error, volatility
- Risk: VaR, max drawdown, correlation matrices
- Holdings: Top 10 per mandate
- Historical: 1 year daily/monthly data

**Appian BPM - Mock Workflow UI**

Mock React components:
- Gantt chart (10-15 workflows: on-track/at-risk/overdue/completed)
- Kanban board (To Do/In Progress/Done)
- Task detail modal
- SLA indicators (green/yellow/red)

**Seismic CMS - Mock Document Repository**

Implementation:
- GCS bucket for files
- PostgreSQL for metadata
- Mock API endpoints:
  ```
  GET /api/mock/documents?type={type}&client={client}
  GET /api/mock/documents/{id}
  GET /api/mock/documents/{id}/download
  GET /api/mock/documents/{id}/preview
  ```

**Mock Data:**
- 30-50 documents (IMAs, reports, compliance, memos)
- Metadata: type, client, date, version, owner, status
- Search/filter capabilities

**Qlik Sense - Mock Dashboards**

🔴 **DECISION NEEDED:** Mock (Chart.js) vs Qlik Sandbox

**Option A (Faster):** Chart.js dashboards
**Option B (More Realistic):** Qlik Sense sandbox with mock data

**HSBC SSO/MFA - Production-Pattern Implementation**

🔴 **DECISION NEEDED:** Okta vs ADFS (CRITICAL - End of Week 2)

**🚨 NOT A MOCK:** Production-ready architecture required

Implementation:
- OAuth 2.0 or SAML 2.0 (match HSBC standard)
- HSBC-branded login page
- MFA (SMS/email/authenticator app)
- Session management (30min idle, 8hr max)
- 20-30 test user credentials (5 personas)
- RBAC production-ready
- Audit logging (7-year retention)
- TLS 1.2+, CSRF protection, rate limiting

### 6.2.3 Production Integration Architecture (🔵 POST-MVP)

**Clearwater - Live ETL Pipeline**

- Method: REST API or file-based ETL
- Schedule: Daily 3:00 AM HKT, complete by 6:00 AM HKT
- SLA: 99% on-time
- Data: Holdings, performance (daily/monthly/YTD), risk, benchmarks, transactions
- Error handling: 3 retries, fallback to cache, alert on failure

**Appian - Live Webhook + REST API**

- Webhooks: Real-time task/workflow events (within 30 seconds)
- REST API: On-demand queries (<1 second response)
- Auth: OAuth 2.0
- Events: Task created/assigned/completed, SLA breaches, approvals

**Seismic - Live REST API**

Phases:
- Phase 1: Read-only sync (daily metadata, real-time retrieval)
- Phase 2: Bi-directional (upload, version control, approvals)
- Auth: OAuth 2.0

**Qlik Sense - Production Embedding**

- Method: iframe + JavaScript API
- SSO: Passthrough from portal
- Data flow: Clearwater ETL → PostgreSQL → Qlik refresh → Portal dashboards
- Schedule: Data as of 6:00 AM HKT

**MS Dynamics - REST API**

- CRM: Client queries, complaints, relationship data
- Finance: Invoicing, payment tracking, billing reconciliation
- Auth: OAuth 2.0
- Frequency: Real-time (invoicing), daily batch (historical), on-demand (queries)

**HSBC SSO - Full Enterprise**

- Replace temp credentials with Active Directory
- SAML 2.0 or OAuth 2.0
- Same flows (no UI changes)
- Same RBAC (no permission changes)

**HSBC HR - Automated Provisioning**

- Method: REST API (preferred) or SFTP
- Schedule: Daily sync, real-time (terminations)
- Critical: User deactivation within 1 hour of termination

## 6.3. Data Store Components

**PDF Reference:** Section 6.3

**🟢 MVP Data Stores:**

```yaml
PostgreSQL 17.x (Cloud SQL): ⚠️
  Size: db-custom-1-3840 (1 vCPU, 3.75GB RAM)
  Storage: 50GB SSD
  Note: Version updated to 17.x per HSBC recommendations (v15 reported as violation)
  Purpose:
    - User accounts, roles, permissions
    - Mock portfolio/workflow/document metadata
    - Audit logs
    - Session data (if not using Redis)

Google Cloud Storage:
  Buckets:
    - documents-mvp: 100GB (mock document files)
    - static-assets: 10GB (frontend assets)
  Class: Standard (single region: asia-east1)
  Note: Using GCS Bucket for file storage and lifecycle management (per HSBC AM standard)

Redis (Optional):
  Tier: Basic, 1GB
  Purpose: Session storage, API caching
```

**🔵 Production Data Stores:**

```yaml
PostgreSQL 17.x (Cloud SQL): ⚠️
  Size: db-custom-4-15360 (4 vCPU, 15GB RAM)
  Storage: 500GB SSD (auto-grow)
  HA: Multi-zone enabled
  Replicas: 2 read replicas
  PITR: Point-in-time recovery enabled
  Note: Version updated to 17.x per HSBC recommendations (v15 reported as violation)
  Purpose:
    - User accounts, roles, permissions
    - Cached portfolio/workflow data
    - Document metadata
    - Audit logs

Google Cloud Storage:
  Buckets:
    - documents-prod: 1TB (multi-region)
    - static-assets-prod: 100GB (multi-region)
  Class: Multi-region
  Note: Using GCS Bucket for file storage and lifecycle management (per HSBC AM standard)
  Versioning: Enabled
  Lifecycle: Archive after 90 days
  CDN: Cloud CDN enabled

Redis (Memorystore):
  Tier: Standard (HA), 5GB
  Purpose: Session storage (HA), API caching, rate limiting
```

## 6.4. Data Flows & Processing

**PDF Reference:** Section 6.4

**Key Data Flows:**

**🟢 MVP Data Flows:**
1. User Login → SSO → Session → PostgreSQL
2. Dashboard Load → BFF → Mock API → PostgreSQL → Frontend
3. Document Upload → Frontend → BFF → GCS → Metadata → PostgreSQL
4. Report Generation → BFF → Mock data → PDF → Download

**🔵 Production Data Flows:**
1. Clearwater ETL → Daily 3AM → PostgreSQL cache → Qlik refresh → Portal
2. Appian Webhooks → Real-time → PostgreSQL → Frontend notifications
3. Seismic Sync → Daily metadata → PostgreSQL → On-demand file retrieval
4. User Provisioning → HR System → Portal API → PostgreSQL → SSO update

## 6.5. Data Flow Diagram

**PDF Reference:** Section 6.5

**🔴 DECISION:** Reference PDF diagrams or recreate?

**Recommendation:** See PDF Section 6.5 for detailed data flow diagrams.

**High-Level Flow:**
```
External Systems → Integration Layer → Application Database → Portal Frontend
                       ↓
                  Audit Logs (PostgreSQL)
```

## 6.6. Database & Storage Design Patterns

**PDF Reference:** Section 6.6

**Design Patterns:**

| Pattern | Implementation | PDF Ref |
|---------|----------------|---------|
| **Connection Pooling** | Prisma connection pool (max 10 MVP, 50 production) | 6.6.1 |
| **Repository Pattern** | Data access abstraction via Prisma repositories | 6.6.2 |
| **Caching Strategy** | Read-through cache for frequently accessed data | 6.6.3 |
| **Audit Logging** | Append-only audit table with triggers | 6.6.4 |
| **Soft Delete** | Logical delete with `deleted_at` timestamp | 6.6.5 |
| **Optimistic Locking** | Version number for concurrent updates | 6.6.6 |

**Database Schema Summary:**

| Table | 🟢 MVP | 🔵 Production | PDF Ref |
|-------|--------|--------------|---------|
| `users` | Test users (20-30) | Production users (200+) | 6.6.7.1 |
| `personas` | 5 persona definitions | Same | 6.6.7.2 |
| `permissions` | Granular permission mappings | Same | 6.6.7.3 |
| `portfolios` | Mock data (5-10) | Live Clearwater sync | 6.6.7.4 |
| `workflows` | Mock Appian data (10-15) | Live Appian sync | 6.6.7.5 |
| `documents` | Mock metadata (30-50) | Seismic sync (1000+) | 6.6.7.6 |
| `audit_logs` | All actions (production-ready) | Same (no change) | 6.6.7.7 |
| `sessions` | If not using Redis | Redis (production) | 6.6.7.8 |

**Full Schema:** See PDF Section 6.6 or Appendix for detailed ER diagrams.

## 6.7. Data Quality & Data Integrity Requirements

**PDF Reference:** Section 6.7

**🟡 BOTH MVP & Production:**

| Requirement | Implementation | PDF Ref |
|-------------|----------------|---------|
| **Referential Integrity** | Foreign key constraints in PostgreSQL | 6.7.1 |
| **Data Validation** | Zod schemas at API layer + DB constraints | 6.7.2 |
| **Audit Trail** | All CUD operations logged (CREATE/UPDATE/DELETE) | 6.7.3 |
| **Immutability** | Audit logs append-only, no updates/deletes | 6.7.4 |
| **Encryption at Rest** | AES-256 (GCP-managed keys MVP, customer-managed production) | 6.7.5 |
| **Backup Verification** | Weekly backup restore tests (MVP), daily (production) | 6.7.6 |

**🔵 Production Additional Requirements:**
- Data quality monitoring (automated checks)
- Reconciliation with source systems (Clearwater, Seismic)
- Data lineage tracking

## 6.8. Data Consumption Scenarios & Components

**PDF Reference:** Section 6.8

**Data Consumption Patterns:**

| Scenario | 🟢 MVP | 🔵 Production | PDF Ref |
|----------|--------|--------------|---------|
| **Dashboard Viewing** | Mock data from PostgreSQL | Live Clearwater via Qlik | 6.8.1 |
| **Report Generation** | Mock portfolio data → PDF | Live Clearwater + templates → PDF | 6.8.2 |
| **Document Search** | PostgreSQL full-text search | PostgreSQL + Seismic API | 6.8.3 |
| **Workflow Tracking** | Mock workflow data queries | Appian REST API queries | 6.8.4 |
| **Data Export** | CSV/Excel export from mock data | CSV/Excel from live data | 6.8.5 |

## 6.9. Test Data Strategy

**PDF Reference:** Section 6.9

**🟢 MVP Test Data Requirements:**

From `mvp-scope-definition.md`:
- **Portfolio:** 5-10 mandates, realistic AUM, 1-year history
- **Workflows:** 10-15 onboarding workflows (various states)
- **Documents:** 30-50 across categories (IMAs, reports, compliance, memos)
- **Users:** 15-20 test users across 5 personas
- **Audit:** Sample logs for testing

**Test Data Quality:**
- Realistic values (no "test123")
- Edge cases (empty states, large datasets, errors)
- Privacy-compliant (no real customer data)
- Refreshable (scripts to regenerate)

**🔵 POST-MVP Test Data:**

From PDF Section 6.9:
- **Anonymized production data** for UAT
- **Synthetic data generation** for load testing (k6)
- **GDPR compliance** (no real customer PII)

**Performance Testing (Production):**
```yaml
Load Testing (k6):
  Scenarios:
    - 200 concurrent users
    - 100 reports/minute
    - Stress: 300% capacity
    - Endurance: 24-hour sustained

Baselines:
  - Login: < 1s
  - Dashboard: < 2s
  - Document retrieval: < 1.5s
  - Search: < 500ms
```

## 6.10. Data Migration Strategy

**PDF Reference:** Section 6.10

**🚨 CRITICAL CONFLICT IDENTIFIED**

PDF describes data migration, but MVP uses mock data with NO migration required.

**🔴 RESOLUTION:**

### 6.10.1 MVP Mock Data Generation Strategy (🟢 Q4 2025)

**NO DATA MIGRATION** - All data is mock/simulated

**Mock Data Generation:**
1. **Database Seeding Scripts:**
   ```bash
   npm run db:seed:users      # Create 20-30 test users
   npm run db:seed:portfolios # Generate 5-10 mock portfolios
   npm run db:seed:workflows  # Create 10-15 mock workflows
   npm run db:seed:documents  # Generate document metadata
   ```

2. **Document File Generation:**
   - Generate 30-50 sample PDFs (IMAs, reports, compliance docs)
   - Upload to GCS with realistic metadata
   - Populate PostgreSQL with file references

3. **Audit Log Samples:**
   - Generate sample audit trails for testing
   - Test compliance reporting

4. **Data Refresh:**
   - Scripts idempotent (can re-run to reset)
   - Useful for testing and demos

### 6.10.2 Post-MVP Data Migration Strategy (🔵 Q1-Q2 2026)

**Reference PDF Section 6.10 for detailed migration procedures:**

**Migration Phases:**
1. **Data Extraction:**
   - Clearwater: Portfolio/mandate data via API
   - Seismic: Document metadata sync
   - Appian: Historical workflow data (optional)

2. **Transformation:**
   - Data cleansing and normalization
   - Schema mapping to portal data model
   - Data quality validation

3. **Loading:**
   - Batch loads with validation checkpoints
   - Incremental migration (by date range)
   - Parallel processing where possible

4. **Validation:**
   - Reconciliation with source systems
   - Data quality checks
   - User acceptance testing

5. **Rollback Plan:**
   - Backup before migration
   - Ability to revert to pre-migration state

**Full Migration Details:** See PDF Section 6.10

---

**Related Pages:**
- [Technical Requirements Overview](./00-overview.md)
- [Requirements](./02-requirements.md)
- [Application Architecture](./05-application-architecture.md)
- [Infrastructure Architecture](./07-infrastructure-architecture.md)
- [Security Architecture](./08-security-architecture.md)
