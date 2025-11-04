# HSBC Client Portal - MVP vs Post-MVP Scope Definition

**Document Version:** 2.0
**Last Updated:** 2025-10-25
**Status:** Approved Scope Definition
**Source of Truth:** This document defines the authoritative MVP scope based on `client-portal-mvp.md`

---

## Document Purpose

This document provides an unambiguous definition of what is **IN SCOPE** for the MVP (Q4 2025) versus **POST-MVP** (H1 2026+). All project artifacts, technology documentation, and implementation plans must align with this scope definition.

**Scope Authority:** The file `hsbc-hk-client-portal/requirements/business-requirements/client-portal-mvp.md` is the single source of truth for MVP scope. This document extracts and clarifies that scope for easy reference.

---

## 🎯 CRITICAL MVP CLARIFICATION - Mock Integration Approach

**MVP IS A UI/UX PROTOTYPE WITH MOCK INTEGRATIONS - NOT PRODUCTION SYSTEM INTEGRATION**

The MVP delivery will focus on:
- **UI Components & User Experience:** Building and validating the complete user interface
- **Mock Applications:** Embedding mock/simulated versions of integrated systems
- **Mock APIs & Data:** All backend integrations use simulated data, not live production systems
- **Production-Ready Patterns:** SSO and RBAC implementations must replicate production patterns exactly

### What This Means for MVP:

| System | MVP Approach | Post-MVP (Production) |
|--------|-------------|----------------------|
| **Clearwater Analytics** | Mock API with sample portfolio data | Live REST API integration with production data |
| **Appian BPM** | Mock workflow UI with simulated task data | Live webhook + REST API with production workflows |
| **Seismic CMS** | Mock document repository with sample files | Live REST API integration with production documents |
| **Qlik Sense** | Mock embedded dashboards OR Qlik sandbox environment | Production Qlik Sense with live data |
| **MS Dynamics** | Not in MVP (Post-MVP only) | Live REST API + OAuth 2.0 integration |
| **HSBC SSO/MFA** | **Production-pattern SSO implementation** (must match production architecture) | Full HSBC enterprise SSO |
| **HSBC HR System** | Mock user provisioning API | Live API or SFTP integration |

### Exception: SSO & RBAC Must Be Production-Ready

While other integrations use mocks, the **authentication and authorization architecture** must:
- ✅ Replicate the exact production SSO pattern
- ✅ Implement production-grade RBAC (role-based access control)
- ✅ Use the same authentication flows as production (even if with test/temporary credentials)
- ✅ Support seamless transition to production SSO in Post-MVP

**Rationale:** Security architecture cannot be "mocked" - it must be production-ready from day one to avoid security debt and re-architecture in Post-MVP.

---

## MVP Timeline

- **MVP Delivery Target:** Q4 2025 (firm deadline)
- **MVP Type:** UI/UX Prototype + Mock Integrations + Production SSO/RBAC
- **Post-MVP Phase 1:** H1 2026 - Live system integrations
- **Post-MVP Phase 2:** H2 2026+ - Advanced features

---

## Functional Requirements - MVP vs Post-MVP

### ✅ IN SCOPE - MVP (Q4 2025)

| Requirement ID | Feature | Description | Priority |
|----------------|---------|-------------|----------|
| **REQ-F-001** | **Role-Based Access Control** | User access based on predefined personas; granular permissions; audit logging | Must Have |
| **REQ-F-002** | **Document Upload and Classification** | Document upload (PDF, DOCX, XLSX, PPTX up to 50MB); auto-tagging; version control; metadata search | Must Have |
| **REQ-F-003** | **Mandate Onboarding Workflow Tracking** | Dashboard displaying Appian workflows; Gantt/Kanban views; task management; SLA monitoring; notifications | Must Have |
| **REQ-F-004** | **KPI Dashboard with Embedded Analytics** | Embedded Qlik Sense dashboards; performance and risk metrics; benchmark comparison; export to PDF/Excel/PPT | Must Have |
| **REQ-F-005** | **Client Report Generation** | **MVP SCOPE LIMITED:** Clearwater test SSO and integration only; basic report viewing; authentication testing | Must Have |
| **REQ-F-006** | **User Administration** | User provisioning; role assignment; access control management; integration with HSBC HR system | Must Have |

### ⏳ POST-MVP (H1 2026+)

| Requirement ID | Feature | Description | Priority | Target Phase |
|----------------|---------|-------------|----------|--------------|
| **REQ-F-005** | **Client Report Generation (FULL)** | Report builder; HSBC-branded templates; ad-hoc reports <5 min; scheduled automation; secure email delivery; FactSet integration for WPB | Must Have | H1 2026 |
| **REQ-F-007** | **Fees and Billing Calculation** | Management fee calculation; performance fee calculation; transaction fee tracking; automated invoice generation; MS Dynamics Finance integration | Critical | H1 2026 |
| **REQ-F-008** | **Notification and Alert System** | Email/in-app notifications; configurable alerts; SLA breach warnings; real-time updates | Should Have | H2 2026 |

---

## Integration Requirements - MVP vs Post-MVP

### ✅ IN SCOPE - MVP (Q4 2025)

**IMPORTANT:** All MVP integrations use **MOCK/SIMULATED** systems except SSO/RBAC which must be production-ready.

| Integration ID | System | MVP Scope (Mock Integration) | Mock Data/UI Requirements | Post-MVP (Production) |
|----------------|--------|------------------------------|---------------------------|----------------------|
| **REQ-I-001** | **Clearwater Analytics** | Mock REST API with sample portfolio data | Realistic portfolio holdings, performance metrics, benchmark data for 5-10 sample mandates | Live REST API integration; daily sync by 6:00 AM HKT |
| **REQ-I-002** | **Appian BPM** | Mock workflow UI with simulated task data | Sample onboarding workflows showing various states (on-track, at-risk, completed); Gantt and Kanban views | Live webhook + REST API; real-time workflow tracking |
| **REQ-I-003** | **Seismic CMS** | Mock document repository with sample files | Sample IMAs, client reports, compliance documents; metadata (type, client, date) | Live REST API; read-only sync initially |
| **REQ-I-004** | **Qlik Sense** | Mock embedded dashboards OR Qlik sandbox environment | KPI visualizations matching production dashboard designs; sample performance/risk metrics | Production Qlik Sense with live data |
| **REQ-I-006** | **HSBC SSO/MFA** | **PRODUCTION-PATTERN SSO** (temporary credentials but production architecture) | Must replicate exact production SSO flow; production-grade RBAC; test/pilot user credentials | Full HSBC enterprise SSO with Active Directory |
| **REQ-I-007** | **HSBC HR System** | Mock user provisioning API | Sample user profiles for 5 personas; simulated provisioning/de-provisioning workflows | Live API or SFTP integration |

### ⏳ POST-MVP (H1 2026+)

| Integration ID | System | Post-MVP Scope | Method | Target Phase |
|----------------|--------|----------------|--------|--------------|
| **REQ-I-003** | **Seismic CMS (FULL)** | Bi-directional sync; document upload; version control | REST API | H1 2026 |
| **REQ-I-005** | **MS Dynamics CRM** | Client queries; complaints; relationship management | REST API + OAuth 2.0 | H1 2026 |
| **REQ-I-005** | **MS Dynamics Finance** | Invoice generation; payment tracking; billing reconciliation | REST API + OAuth 2.0 | H1 2026 |
| **REQ-I-006** | **HSBC SSO (FULL)** | Full SSO integration with HSBC network | SAML 2.0 / OAuth 2.0 | H1 2026 |

### ❌ NOT IN REQUIREMENTS

The following systems are **NOT mentioned** in the MVP requirements document and should NOT be included without explicit scope change approval:

- IBM BPM (Appian is the approved BPM system)
- FactSet Digital Portal (only in Post-MVP for WPB, not MVP)
- PowerAutomate workflows
- SAP integrations
- Any additional CRM systems beyond MS Dynamics

---

## MVP Mock Integration Strategy

### Overview

The MVP adopts a **"UI-First, Mock-Backend"** approach to accelerate development and validate user experience before committing to complex system integrations. This approach:

✅ **Reduces Risk:** Validates UX/UI with users before investing in production integrations
✅ **Accelerates Timeline:** No dependency on vendor API availability or production system access
✅ **Lowers Cost:** Minimal infrastructure and licensing costs for MVP pilot
✅ **Enables Iteration:** Easy to modify mock data/workflows based on user feedback
✅ **Production-Ready Architecture:** All mock integrations designed for seamless Post-MVP transition

### Mock Data Requirements

#### Clearwater Analytics (REQ-I-001) - Mock Portfolio Data

**Mock API must provide:**
- **5-10 sample mandates** with realistic names and AUM values
- **Performance metrics:** YTD return, Sharpe ratio, alpha, beta, tracking error, volatility
- **Risk metrics:** VaR (Value at Risk), maximum drawdown, correlation matrices
- **Holdings data:** Top 10 holdings per mandate with asset allocation breakdowns
- **Benchmark data:** Corresponding benchmarks for performance comparison
- **Historical data:** Minimum 1 year of daily/monthly performance history for charting

**Mock API endpoints:**
- `GET /api/mock/portfolios` - List of portfolios
- `GET /api/mock/portfolios/{id}/performance` - Performance metrics
- `GET /api/mock/portfolios/{id}/risk` - Risk analytics
- `GET /api/mock/portfolios/{id}/holdings` - Current holdings
- `GET /api/mock/portfolios/{id}/history` - Historical performance

**Data refresh simulation:** Mock API should simulate "data refresh status" (last updated timestamp, refresh success/failure)

#### Appian BPM (REQ-I-002) - Mock Workflow Data

**Mock UI must display:**
- **10-15 sample mandate onboarding workflows** in various states:
  - 3-4 workflows "On Track" (green status)
  - 2-3 workflows "At Risk" (yellow status, nearing SLA deadline)
  - 1-2 workflows "Overdue" (red status, SLA breached)
  - 2-3 workflows "Completed" (historical reference)
- **Task details for each workflow:**
  - Task name, owner, status, due date, actual completion date
  - Dependencies between tasks
  - Comments/notes history
  - Approval stages and approval status

**Mock UI components:**
- Gantt chart view showing timeline and dependencies
- Kanban board view showing tasks by status (To Do, In Progress, Done)
- Task detail modal with full workflow history
- SLA monitoring indicators (green/yellow/red status)

**Workflow state transitions:** Mock UI should allow status updates (task completion, reassignment) with simulated webhook notifications

#### Seismic CMS (REQ-I-003) - Mock Document Repository

**Mock document repository must include:**
- **30-50 sample documents** across categories:
  - Investment Management Agreements (IMAs): 10-15 documents
  - Client reports: 10-15 documents
  - Compliance documents: 5-10 documents
  - Internal memos: 5-10 documents
- **Metadata for each document:**
  - Document type, client name, date created/modified, version, owner, status (draft/final/signed)
- **Search/filter capabilities:**
  - Filter by document type, client, date range, status
  - Full-text search simulation (keyword matching against document titles/descriptions)
- **Document preview:** PDF/DOCX preview in browser (can use sample files)

**Mock API endpoints:**
- `GET /api/mock/documents?type={type}&client={client}&dateFrom={date}&dateTo={date}` - Search/filter
- `GET /api/mock/documents/{id}` - Document metadata
- `GET /api/mock/documents/{id}/download` - Download document file
- `GET /api/mock/documents/{id}/preview` - Preview document

#### Qlik Sense (REQ-I-004) - Mock Embedded Dashboards

**Two approaches (choose based on feasibility):**

**Option A: Mock Dashboards (Faster)**
- Build mock dashboards using Chart.js, D3.js, or similar charting library
- Embed mock dashboards in iframe mimicking Qlik Sense UI
- Use mock Clearwater data (REQ-I-001) as data source
- Implement drill-down and filtering interactions

**Option B: Qlik Sense Sandbox (More Realistic)**
- Set up Qlik Sense sandbox environment with sample data
- Use actual Qlik Sense embedding framework
- Embed real Qlik dashboards with mock data loaded into Qlik
- Validate embedding patterns and SSO integration

**Required KPI visualizations:**
- Summary cards: Total AUM, YTD performance, risk metrics
- Performance charts: Time-series line charts showing portfolio vs. benchmark
- Risk charts: VaR charts, correlation heatmaps
- Attribution analysis: Waterfall charts showing performance drivers
- Asset allocation: Pie/donut charts showing holdings breakdown

**Export functionality:** Mock export to PDF/Excel/PowerPoint (generate sample files or use print-to-PDF)

#### HSBC SSO/MFA (REQ-I-006) - Production-Pattern Implementation

**CRITICAL: This is NOT a mock - must be production-ready architecture**

**Required implementation:**
- **Authentication service** matching production SSO pattern:
  - OAuth 2.0 or SAML 2.0 flow (match HSBC standard)
  - Login page with HSBC branding
  - MFA support (SMS, email, or authenticator app)
  - Session management with configurable timeout
- **Test user credentials** for 5 personas:
  - Portfolio Director (admin access)
  - Operations Manager (workflow management access)
  - Client Relations Manager (reporting access)
  - Analyst (read-only access)
  - Compliance Officer (compliance/audit access)
- **Role-Based Access Control (RBAC):**
  - Granular permissions mapped to personas
  - Access control enforced at API and UI levels
  - Audit logging of all authentication/authorization events
- **Production transition readiness:**
  - Architecture allows swapping test credentials for HSBC Active Directory
  - No code changes required to enable full SSO in Post-MVP

**Security requirements:**
- TLS 1.2+ encryption
- Secure token storage (JWT with HttpOnly cookies or secure localStorage)
- CSRF protection
- Rate limiting on login attempts
- Comprehensive audit logging

#### HSBC HR System (REQ-I-007) - Mock User Provisioning

**Mock API must support:**
- **Sample user profiles** for 15-20 test users across 5 personas
- **User provisioning workflow:**
  - Create new user with role assignment
  - Update user roles and client assignments
  - Deactivate/terminate user (soft delete)
- **User profile data:**
  - Name, email, employee ID, department, manager
  - Assigned persona (Portfolio Director, Operations Manager, etc.)
  - Client/mandate assignments
  - Active/inactive status

**Mock API endpoints:**
- `GET /api/mock/users` - List all users
- `POST /api/mock/users` - Create new user
- `PUT /api/mock/users/{id}` - Update user
- `DELETE /api/mock/users/{id}` - Deactivate user
- `GET /api/mock/users/{id}/access` - Get user access permissions

**Simulated workflows:**
- User request → approval → provisioning (5-minute simulated delay)
- Termination notification → deactivation (24-hour simulated delay)

### Mock-to-Production Transition Strategy

**Architecture Principles for Seamless Transition:**

1. **API Abstraction Layer:** All UI components call through abstraction layer
   - MVP: Abstraction layer routes to mock APIs
   - Post-MVP: Abstraction layer routes to production APIs
   - **NO UI code changes** required for transition

2. **Configuration-Driven:** Mock vs. production determined by environment config
   ```javascript
   // Example environment config
   {
     "integrations": {
       "clearwater": {
         "enabled": true,
         "mock": true,  // Set to false for production
         "mockApiUrl": "http://localhost:3001/api/mock/clearwater",
         "productionApiUrl": "https://api.clearwater.com/v1"
       }
     }
   }
   ```

3. **Interface Contracts:** Mock APIs must match production API contracts exactly
   - Same request/response schemas
   - Same error handling patterns
   - Same authentication headers
   - Documented with OpenAPI/Swagger specs

4. **Data Volume Testing:** Mock data should approximate production data volumes
   - Pagination patterns tested with realistic page sizes
   - Search performance validated with 100+ mock documents
   - Dashboard rendering tested with full 12-month history

5. **Error Handling:** Mock APIs should simulate common error scenarios
   - 500 Internal Server Error (system unavailable)
   - 503 Service Unavailable (temporary outage)
   - 429 Too Many Requests (rate limiting)
   - 404 Not Found (missing data)
   - Network timeout scenarios

### MVP Success Criteria with Mock Integrations

**User Acceptance Criteria:**
- ✅ Users can complete all 4 use cases (UC1-UC4) using mock data
- ✅ User workflows feel realistic and production-like
- ✅ Mock data sufficient to validate UI/UX decisions
- ✅ Performance meets targets even with mock data (dashboard <3s, search <2s)

**Technical Acceptance Criteria:**
- ✅ Mock API contracts documented and match expected production contracts
- ✅ Abstraction layer allows environment-based mock/production switching
- ✅ SSO/RBAC architecture production-ready (no mocks)
- ✅ All error scenarios handled gracefully
- ✅ Mock data covers edge cases (empty states, large data sets, error states)

**Transition Readiness Criteria:**
- ✅ Production API integration design documented
- ✅ Production API authentication tested (even if with sandbox accounts)
- ✅ Data migration plan defined (if needed)
- ✅ No breaking changes required to switch from mock to production

---

## Non-Functional Requirements - MVP Targets

**NOTE:** All performance targets apply to MVP with mock data. Architecture must support these targets with production data volumes in Post-MVP.

### Performance Requirements (MVP)

| Requirement ID | Metric | MVP Target (Mock Data) | Production Target (Post-MVP) | Rationale |
|----------------|--------|----------------------|---------------------------|-----------|
| **REQ-P-001** | Dashboard Load Time | ≤ 3 seconds (95% of requests) | ≤ 3 seconds (95% of requests) | User productivity |
| **REQ-P-002** | Ad-hoc Report Generation | < 5 minutes (90% of requests) - **MOCK ONLY** | < 5 minutes (90% of requests) | Client SLA expectations |
| **REQ-P-002** | Standard Report Generation | < 30 seconds (95% of requests) - **MOCK ONLY** | < 30 seconds (95% of requests) | Client SLA expectations |
| **REQ-P-003** | Data Refresh SLA | **SIMULATED** - Mock data refresh simulation | 99% on-time by 6:00 AM HKT | Business decision timing |
| **REQ-P-004** | Concurrent User Capacity | 20-30 concurrent users (pilot scale) | 200 concurrent users | MVP pilot vs. production scale |
| **REQ-P-004** | Report Processing Capacity | 10-20 reports/minute (pilot scale) | 100 reports/minute | MVP pilot vs. production scale |
| **REQ-P-005** | Document Search Performance | < 2 seconds (95% of queries) | < 2 seconds (95% of queries) | User workflow efficiency |

### Usability Requirements (MVP)

| Requirement ID | Metric | Target |
|----------------|--------|--------|
| **REQ-U-001** | Primary Task Clicks | Maximum 3 clicks to complete |
| **REQ-U-001** | Mobile Responsiveness | Tablet-optimized (phone optimization post-MVP) |
| **REQ-U-002** | Accessibility | WCAG 2.1 Level AA compliance |
| **REQ-U-003** | Design Standards | HSBC internal design system |

### Security Requirements (MVP)

| Requirement ID | Metric | Target |
|----------------|--------|--------|
| **REQ-S-001** | Authentication | Temporary credentials for MVP; MFA for sensitive operations |
| **REQ-S-001** | SSO Integration | **POST-MVP** (temporary workaround for MVP pilot) |
| **REQ-S-002** | Access Control | Role-based with granular permissions; audit logging |
| **REQ-S-003** | Data Encryption | TLS 1.2+ in transit; encryption at rest |
| **REQ-S-004** | Audit Trail | Comprehensive logging; 7-year retention |

### Reliability Requirements (MVP)

| Requirement ID | Metric | Target |
|----------------|--------|--------|
| **REQ-R-001** | Portal Uptime SLA | **99.5%** (business-critical operations) |
| **REQ-R-001** | Business Hours Uptime | 99.9% (6:00 AM - 8:00 PM HKT) |
| **REQ-R-001** | Maintenance Windows | Sundays 12:00 AM - 6:00 AM HKT |
| **REQ-R-002** | Recovery Point Objective (RPO) | **4 hours** for data loss |
| **REQ-R-002** | Recovery Time Objective (RTO) | **8 hours** for system restoration |
| **REQ-R-003** | Backup Frequency | Daily incremental; weekly full |
| **REQ-R-003** | Backup Retention | 30 days online; 7 years archived |

**CRITICAL NOTE:** These are the official MVP targets from requirements. Any conflicting values in other documentation must be resolved to match these.

---

## Constraints and Assumptions - MVP

### Technical Constraints (MVP)

1. **Hosting Platform:** Must use Google Cloud Platform (GCP) for MVP hosting
   - Migration to HSBC on-premise infrastructure is **POST-MVP**
   - GCP hosting must be approved by HSBC IT Security by Q3 2025

2. **Interface:** Web-based responsive design only
   - No native mobile apps in MVP scope
   - Tablet-optimized; phone optimization is **POST-MVP**

3. **Authentication:** SSO integration delayed to **POST-MVP**
   - MVP uses temporary credentials for pilot users
   - Due to HSBC security approval timelines

4. **Budget:** MVP budget to be confirmed with sponsor

5. **Timeline:** **Firm deadline** - Must deliver MVP to pilot users by Q4 2025

### Business Constraints (MVP)

1. Limited to HSBC AM internal staff only (no external client access in MVP)
2. HSBC design standards and branding required
3. GDPR, HKMA, and local HK regulatory compliance mandatory
4. All vendor integrations must use HSBC-approved authentication methods

### Critical Assumptions

| # | Assumption | Impact if Incorrect | Validation Owner |
|---|------------|---------------------|------------------|
| 1 | Clearwater API supports minimum 500 requests/hour | Integration delays; MVP timeline risk | Wilson TAI |
| 2 | User personas finalized prior to MVP deployment | Rework of RBAC and UI design | Marvis Lau |
| 3 | Appian workflows available for integration by Month 2 | Mandate tracking dashboard delayed | Wilson TAI |
| 4 | Seismic API supports read-only access with 2-second response | Document search performance degraded | Wilson TAI |
| 5 | GCP approved by HSBC IT Security by Q3 2025 | Platform change mid-project; timeline impact | Siu Kit FONG |
| 6 | MS Dynamics integration deferred to Post-MVP | No impact on MVP scope | Jason Morrissey |
| 7 | Qlik Sense licenses and embedding framework available | KPI dashboard implementation blocked | Wilson TAI |

---

## Explicitly Out of Scope

### ❌ OUT OF SCOPE - MVP and Post-MVP

The following features are **NEVER in scope** for this project (any phase):

1. **Native Mobile Applications** (iOS/Android apps)
   - Rationale: MVP focuses on desktop workflows; native apps require significant additional investment

2. **External Client Portal Access** (direct client login)
   - Rationale: External client access requires additional security, legal, compliance considerations beyond scope

3. **Real-Time Trading or Order Management**
   - Rationale: Trading workflows have separate systems; portal focuses on reporting and client service

4. **CRM Migration or Replacement**
   - Rationale: Portal integrates with MS Dynamics for read-only access; not replacing CRM system of record

5. **Email/Communication Platform Replacement**
   - Rationale: Portal provides notifications only; not replacing Outlook/Teams

6. **Data Warehouse/Lake Development**
   - Rationale: Portal consumes data from existing sources; not creating new data architecture

### ⏸️ OUT OF SCOPE - MVP Only (Deferred to Post-MVP)

1. **Infrastructure Migration to HSBC Internal Systems**
   - MVP hosted on GCP
   - Migration to HSBC on-premise is post-MVP future phase

2. **Phone-Optimized Mobile Interface**
   - MVP supports tablet-responsive design only
   - Phone optimization deferred to post-MVP

3. **Multi-Language Support**
   - English only for MVP
   - Traditional Chinese support to be determined (Open Question #5)

---

## Success Metrics - MVP Targets

| KPI | Current State | MVP Target | Measurement Method | Timeline |
|-----|---------------|------------|-------------------|----------|
| **Mandate Onboarding Cycle Time** | 40+ days | ≤ 30 days (25% reduction) | Appian automated tracking | Q1 2026 (3 months post-MVP) |
| **Report Generation Time** | 2-3 hours (ad-hoc) | 90% in < 5 minutes | System telemetry | Q4 2025 (end of MVP pilot) |
| **Data Refresh SLA Compliance** | 85% on-time (by 8AM) | 99% on-time (by 6AM) | Automated ETL monitoring | Q4 2025 (end of MVP pilot) |
| **User Adoption Rate** | N/A (new system) | 80% of target users active within 2 months | Login analytics | Q1 2026 |
| **User Satisfaction (NPS)** | Baseline TBD | NPS ≥ 40 | Quarterly surveys | Q1 2026 |
| **System Uptime** | Various legacy systems | 99.5% portal uptime | Monitoring tools | Monthly |
| **Support Ticket Volume** | Baseline TBD | < 10 tickets/month (Severity 1/2) | Service desk tracking | Monthly |

---

## MVP Feature Priority Matrix

### Must Have (Blocking for MVP Launch)

- ✅ REQ-F-001: Role-Based Access Control
- ✅ REQ-F-002: Document Upload and Classification
- ✅ REQ-F-003: Mandate Onboarding Workflow Tracking
- ✅ REQ-F-004: KPI Dashboard with Embedded Analytics
- ✅ REQ-F-005: Client Report Generation (TEST ONLY)
- ✅ REQ-F-006: User Administration
- ✅ REQ-I-001: Clearwater Integration
- ✅ REQ-I-002: Appian BPM Integration
- ✅ REQ-I-003: Seismic Integration (READ-ONLY)
- ✅ REQ-I-004: Qlik Sense Embedding
- ✅ REQ-I-006: Authentication (Temporary Credentials)
- ✅ REQ-I-007: HSBC HR System Integration

### Should Have (Deferred if Timeline Risk)

- ⏳ Advanced search filters for documents
- ⏳ Custom dashboard layouts per user
- ⏳ Bulk document operations
- ⏳ Advanced reporting templates

### Won't Have in MVP (Post-MVP Phase 1)

- ❌ REQ-F-005: Full Client Reporting Automation
- ❌ REQ-F-007: Fees and Billing Calculation
- ❌ REQ-F-008: Notification and Alert System
- ❌ REQ-I-003: Seismic Bi-directional Sync
- ❌ REQ-I-005: MS Dynamics Integration
- ❌ REQ-I-006: Full HSBC SSO Integration

### Won't Have in MVP (Post-MVP Phase 2+)

- ❌ Phone-optimized mobile interface
- ❌ Multi-language support
- ❌ Advanced workflow automation
- ❌ Predictive analytics and AI features
- ❌ Integration with additional external systems

---

## Open Questions Requiring Decisions

| # | Question | Decision Needed By | Owner | Status |
|---|----------|-------------------|-------|--------|
| 1 | What is the exact MVP budget allocation and payment schedule? | End of Week 1 | Edgar Gehringer / Jason Morrissey | Open |
| 2 | Can Clearwater guarantee 99% on-time data refresh by 6:00 AM HKT? | End of Month 1 | Wilson TAI / Clearwater vendor | Open |
| 3 | Will HSBC IT approve GCP hosting for MVP? | End of Week 2 | Siu Kit FONG | Open |
| 4 | What are specific HSBC Life insurance requirements differing from AM? | End of Month 1 | Winky / Marvis Lau | Open |
| 5 | Do we need multi-language (English, Traditional Chinese) for MVP? | End of Month 1 | Marvis Lau / User reps | Open |
| 6 | Confirm disaster recovery RTO/RPO - 8h/4h acceptable? | End of Month 1 | Siu Kit FONG / Edgar Gehringer | Open |
| 7 | FactSet Digital Portal in MVP or defer to post-MVP for WPB? | End of Month 1 | Joe (WPB) / Jason Morrissey | Open |
| 8 | Specific HKMA/MAS compliance requirements beyond GDPR? | End of Month 1 | Compliance team / Wilson TAI | Open |

---

## Change Control Process

Any changes to this MVP scope definition require:

1. **Written change request** submitted to Jason Morrissey (Initiative Lead)
2. **Impact assessment** on timeline, budget, and resources
3. **Approval from Business Owner** (Edgar Gehringer)
4. **Updated documentation** in all affected artifacts
5. **Communication** to all stakeholders

**Scope creep is a HIGH-PRIORITY RISK** - strict change control is mandatory.

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-25 | Claude Code | Initial MVP scope definition extracted from client-portal-mvp.md v1.3 |

---

## References

- **Source Document:** `hsbc-hk-client-portal/requirements/business-requirements/client-portal-mvp.md` (v1.3)
- **Related Documents:**
  - `requirements/business-requirements/user-personas-am.md`
  - `requirements/business-requirements/user-personas-life.md`
  - `requirements/business-requirements/user-personas-wpb.md`
  - Technology Architecture Document (to be aligned with this scope)
  - Implementation Plan (to be created based on this scope)
