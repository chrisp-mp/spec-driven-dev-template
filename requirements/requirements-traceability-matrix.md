# Requirements Traceability Matrix (RTM)

**Document Version:** 2.0
**Last Updated:** 2025-10-25
**Status:** Active
**Purpose:** Track all requirements from business needs through implementation and testing

---

## Document Purpose

This Requirements Traceability Matrix (RTM) provides bidirectional traceability between:
- Business objectives and functional requirements
- Functional requirements and technical implementations
- Requirements and test cases
- MVP vs Post-MVP scope mapping

---

## 🎯 CRITICAL: MVP Mock Integration Approach

**MVP = UI/UX PROTOTYPE WITH MOCK INTEGRATIONS (Except SSO/RBAC which must be production-ready)**

All integration requirements (REQ-I-001 through REQ-I-007) in MVP use **mock/simulated** systems:
- **Clearwater** (REQ-I-001): Mock REST API with sample portfolio data
- **Appian BPM** (REQ-I-002): Mock workflow UI with simulated task data
- **Seismic CMS** (REQ-I-003): Mock document repository with sample files
- **Qlik Sense** (REQ-I-004): Mock dashboards OR Qlik sandbox environment
- **HSBC SSO/MFA** (REQ-I-006): **EXCEPTION** - Production-pattern implementation (no mock)
- **HSBC HR** (REQ-I-007): Mock user provisioning API

**See `mvp-scope-definition.md` Section "MVP Mock Integration Strategy" for detailed mock data requirements and API specifications.**

---

## Functional Requirements Traceability

### MVP Requirements (Q4 2025)

| Req ID | Requirement Name | Business Objective | User Persona | Use Case | MVP Phase | Priority | Implementation Status | Test Case IDs | Notes |
|--------|------------------|-------------------|--------------|----------|-----------|----------|---------------------|---------------|-------|
| **REQ-F-001** | Role-Based Access Control | Secure data access; compliance | All personas | UC1, UC2, UC3, UC4 | MVP | Must Have | Not Started | TC-SEC-001 to TC-SEC-010 | Blocking requirement |
| **REQ-F-002** | Document Upload and Classification | Centralized document management | Compliance Officer, Operations Manager | UC4 | MVP | Must Have | Not Started | TC-DOC-001 to TC-DOC-015 | 50MB file size limit |
| **REQ-F-003** | Mandate Onboarding Workflow Tracking | Reduce onboarding cycle time by 25% | Operations Manager | UC2 | MVP | Must Have | Not Started | TC-WF-001 to TC-WF-020 | Depends on REQ-I-002 (Appian) |
| **REQ-F-004** | KPI Dashboard with Embedded Analytics | Real-time decision making; transparency | Portfolio Director, Analyst | UC3 | MVP | Must Have | Not Started | TC-DASH-001 to TC-DASH-025 | Depends on REQ-I-001, REQ-I-004 |
| **REQ-F-005** | Client Report Generation (Test Only) | **MVP: Test SSO/integration only** | Client Relations Manager | UC1 | MVP | Must Have | Not Started | TC-RPT-001 to TC-RPT-005 | **LIMITED SCOPE FOR MVP** |
| **REQ-F-006** | User Administration | User lifecycle management | System Admin | N/A | MVP | Must Have | Not Started | TC-ADM-001 to TC-ADM-012 | Depends on REQ-I-007 (HR system) |

### Post-MVP Requirements (H1 2026+)

| Req ID | Requirement Name | Business Objective | User Persona | Use Case | Post-MVP Phase | Priority | Implementation Status | Test Case IDs | Notes |
|--------|------------------|-------------------|--------------|----------|----------------|----------|---------------------|---------------|-------|
| **REQ-F-005** | Client Report Generation (Full) | Automate reporting; reduce manual effort by 50% | Client Relations Manager | UC1 | Post-MVP Phase 1 | Must Have | Not Started | TC-RPT-006 to TC-RPT-050 | Full automation + FactSet |
| **REQ-F-007** | Fees and Billing Calculation | Automated fee calculation; billing accuracy | CFO, Finance team | N/A | Post-MVP Phase 1 | Critical | Not Started | TC-BILL-001 to TC-BILL-030 | Depends on REQ-I-005 (MS Dynamics) |
| **REQ-F-008** | Notification and Alert System | Proactive communication; SLA compliance | All personas | UC2, UC3 | Post-MVP Phase 2 | Should Have | Not Started | TC-NOTIF-001 to TC-NOTIF-020 | Email + in-app notifications |

---

## Integration Requirements Traceability

### MVP Integrations (Q4 2025) - MOCK IMPLEMENTATIONS

**IMPORTANT:** All MVP integrations except SSO/RBAC use mock/simulated systems.

| Req ID | Integration | System | MVP Implementation | Mock/Production | Dependent Functional Reqs | Integration Status | Test Case IDs | Vendor Contact | Notes |
|--------|-------------|--------|-------------------|----------------|---------------------------|-------------------|---------------|----------------|-------|
| **REQ-I-001** | Clearwater Analytics | Data Provider | **MOCK REST API** with 5-10 sample mandates | MOCK | REQ-F-004, REQ-F-005 | Not Started | TC-INT-CW-MOCK-001 to TC-INT-CW-MOCK-020 | N/A (Mock) | See mock data requirements in mvp-scope-definition.md |
| **REQ-I-002** | Appian BPM | Workflow Engine | **MOCK WORKFLOW UI** with 10-15 sample workflows | MOCK | REQ-F-003 | Not Started | TC-INT-APP-MOCK-001 to TC-INT-APP-MOCK-015 | N/A (Mock) | Gantt/Kanban views with simulated data |
| **REQ-I-003** | Seismic CMS | Document Mgmt | **MOCK DOCUMENT REPOSITORY** with 30-50 sample docs | MOCK | REQ-F-002 | Not Started | TC-INT-SES-MOCK-001 to TC-INT-SES-MOCK-010 | N/A (Mock) | Sample IMAs, reports, compliance docs |
| **REQ-I-004** | Qlik Sense | Analytics Platform | **MOCK DASHBOARDS** OR Qlik sandbox environment | MOCK/SANDBOX | REQ-F-004 | Not Started | TC-INT-QLK-MOCK-001 to TC-INT-QLK-MOCK-012 | N/A (Mock) or Wilson TAI (Sandbox) | Chart.js/D3.js OR real Qlik with sample data |
| **REQ-I-006** | HSBC SSO/MFA | Identity Provider | **PRODUCTION-PATTERN SSO** (temporary credentials) | **PRODUCTION** | REQ-F-001, REQ-F-006 | Not Started | TC-INT-SSO-001 to TC-INT-SSO-005 | Siu Kit FONG | **MUST BE PRODUCTION-READY** |
| **REQ-I-007** | HSBC HR System | HR Data Source | **MOCK USER PROVISIONING API** with 15-20 test users | MOCK | REQ-F-006 | Not Started | TC-INT-HR-MOCK-001 to TC-INT-HR-MOCK-008 | N/A (Mock) | Simulated provisioning workflows |

### Post-MVP Integrations (H1 2026+)

| Req ID | Integration | System | Method | Post-MVP Scope | Dependent Functional Reqs | Integration Status | Test Case IDs | Target Phase | Notes |
|--------|-------------|--------|--------|----------------|---------------------------|-------------------|---------------|--------------|-------|
| **REQ-I-003** | Seismic CMS (Full) | Document Mgmt | REST API | Bi-directional sync; upload/versioning | REQ-F-002 | Not Started | TC-INT-SES-011 to TC-INT-SES-030 | Post-MVP Phase 1 | Upload capability added |
| **REQ-I-005** | MS Dynamics CRM | CRM System | REST + OAuth 2.0 | Client queries; complaints; relationships | REQ-F-007 | Not Started | TC-INT-DYN-CRM-001 to TC-INT-DYN-CRM-020 | Post-MVP Phase 1 | Read-only access |
| **REQ-I-005** | MS Dynamics Finance | Finance System | REST + OAuth 2.0 | Invoicing; payment tracking; billing | REQ-F-007 | Not Started | TC-INT-DYN-FIN-001 to TC-INT-DYN-FIN-025 | Post-MVP Phase 1 | Integration for fees module |
| **REQ-I-006** | HSBC SSO (Full) | Identity Provider | SAML 2.0 / OAuth 2.0 | Full SSO integration | REQ-F-001 | Not Started | TC-INT-SSO-006 to TC-INT-SSO-020 | Post-MVP Phase 1 | Replace temporary credentials |

---

## Non-Functional Requirements Traceability

### Performance Requirements (MVP)

**NOTE:** MVP performance targets apply to mock data. Architecture must scale to production targets in Post-MVP.

| Req ID | Requirement | Metric | MVP Target (Mock Data) | Production Target (Post-MVP) | Measurement Method | Test Case IDs | Acceptance Criteria | Status |
|--------|-------------|--------|----------------------|---------------------------|-------------------|---------------|-------------------|--------|
| **REQ-P-001** | Dashboard Load Time | Page load time | ≤ 3 seconds (95% of requests) | ≤ 3 seconds (95% of requests) | Browser performance API | TC-PERF-001 to TC-PERF-005 | Load test with 20-30 concurrent users (MVP pilot) | Not Started |
| **REQ-P-002** | Ad-hoc Report Generation | Report generation time | **MOCK ONLY** - < 5 min | < 5 minutes (90% of requests) | Application telemetry | TC-PERF-MOCK-006 to TC-PERF-MOCK-010 | Mock report generation | Not Started |
| **REQ-P-002** | Standard Report Generation | Report generation time | **MOCK ONLY** - < 30 sec | < 30 seconds (95% of requests) | Application telemetry | TC-PERF-MOCK-011 to TC-PERF-MOCK-015 | Mock template rendering | Not Started |
| **REQ-P-003** | Data Refresh SLA | ETL completion time | **SIMULATED** - Mock refresh | 99% on-time by 6:00 AM HKT | Monitoring/alerting | TC-PERF-MOCK-016 to TC-PERF-MOCK-020 | Simulated refresh status | Not Started |
| **REQ-P-004** | Concurrent User Capacity | System capacity | 20-30 concurrent users (pilot) | 200 concurrent users | Load testing | TC-PERF-021 to TC-PERF-025 | Pilot-scale load testing | Not Started |
| **REQ-P-004** | Report Processing Capacity | Throughput | 10-20 reports/minute (pilot) | 100 reports/minute | Load testing | TC-PERF-026 to TC-PERF-030 | Pilot-scale throughput | Not Started |
| **REQ-P-005** | Document Search Performance | Search response time | < 2 seconds (95% of queries) | < 2 seconds (95% of queries) | Application telemetry | TC-PERF-031 to TC-PERF-035 | Mock document search (30-50 docs) | Not Started |

### Security Requirements (MVP)

| Req ID | Requirement | Security Control | Implementation | Test Case IDs | Compliance Mapping | Status |
|--------|-------------|------------------|----------------|---------------|-------------------|--------|
| **REQ-S-001** | Authentication & Authorization | Temporary credentials + MFA | Identity management service | TC-SEC-001 to TC-SEC-010 | GDPR, HKMA | Not Started |
| **REQ-S-002** | Role-Based Access Control | Granular permissions + audit logging | Authorization framework | TC-SEC-011 to TC-SEC-020 | GDPR, HKMA | Not Started |
| **REQ-S-003** | Data Protection | TLS 1.2+ in transit; encryption at rest | Encryption services | TC-SEC-021 to TC-SEC-030 | GDPR, HKMA | Not Started |
| **REQ-S-004** | Audit Trail | Comprehensive logging; 7-year retention | Logging infrastructure | TC-SEC-031 to TC-SEC-040 | GDPR, HKMA, MAS | Not Started |

### Compliance Requirements (MVP)

| Req ID | Requirement | Regulation | Implementation | Test Case IDs | Compliance Owner | Status |
|--------|-------------|------------|----------------|---------------|------------------|--------|
| **REQ-C-001** | Regulatory Compliance | GDPR, HKMA, MAS | Data retention policies; configurable per jurisdiction | TC-COMP-001 to TC-COMP-015 | Compliance team / Wilson TAI | Not Started |
| **REQ-C-002** | Data Residency | GDPR, HK data protection laws | Geographic data storage controls | TC-COMP-016 to TC-COMP-025 | Compliance team / Siu Kit FONG | Not Started |

### Reliability Requirements (MVP)

| Req ID | Requirement | Metric | Target | Measurement Method | Test Case IDs | Status |
|--------|-------------|--------|--------|-------------------|---------------|--------|
| **REQ-R-001** | System Availability | Uptime SLA | **99.5%** portal; 99.9% business hours (6AM-8PM HKT) | Monitoring tools | TC-REL-001 to TC-REL-010 | Not Started |
| **REQ-R-002** | Disaster Recovery | RTO / RPO | RTO: 8 hours / RPO: 4 hours | DR testing | TC-REL-011 to TC-REL-020 | Not Started |
| **REQ-R-003** | Data Backup | Backup frequency & retention | Daily incremental; weekly full; 30 days online; 7 years archived | Backup monitoring | TC-REL-021 to TC-REL-030 | Not Started |

---

## Use Case to Requirements Mapping

| Use Case ID | Use Case Name | Primary Actor | Functional Requirements | Integration Requirements | NFRs | Priority |
|-------------|---------------|---------------|------------------------|---------------------|------|----------|
| **UC1** | Generate Ad-Hoc Client Report | Client Relations Manager | REQ-F-005 (test only in MVP) | REQ-I-001 (Clearwater) | REQ-P-002, REQ-S-003, REQ-S-004 | Must Have |
| **UC2** | Track Mandate Onboarding Progress | Operations Manager | REQ-F-003, REQ-F-001 | REQ-I-002 (Appian) | REQ-P-001, REQ-S-002, REQ-S-004 | Must Have |
| **UC3** | Monitor KPI Dashboard | Portfolio Director | REQ-F-004, REQ-F-001 | REQ-I-001 (Clearwater), REQ-I-004 (Qlik) | REQ-P-001, REQ-P-003, REQ-S-002 | Must Have |
| **UC4** | Access Client Documents | Compliance Officer | REQ-F-002, REQ-F-001 | REQ-I-003 (Seismic - read-only) | REQ-P-005, REQ-S-002, REQ-S-004, REQ-C-001 | Must Have |

---

## User Persona to Requirements Mapping

| User Persona | Primary Use Cases | Functional Requirements | Key Integrations | Notes |
|--------------|-------------------|------------------------|-----------------|-------|
| **Portfolio Director** | UC3: Monitor KPI Dashboard | REQ-F-004, REQ-F-001 | Clearwater, Qlik Sense | Real-time performance visibility |
| **Operations Manager** | UC2: Track Mandate Onboarding | REQ-F-003, REQ-F-001 | Appian BPM | Workflow bottleneck identification |
| **Client Relations Manager** | UC1: Generate Ad-Hoc Reports | REQ-F-005, REQ-F-001 | Clearwater | MVP: test integration only |
| **Compliance Officer** | UC4: Access Client Documents | REQ-F-002, REQ-F-001 | Seismic CMS (read-only) | Audit documentation retrieval |
| **Analyst** | UC3: Monitor KPI Dashboard | REQ-F-004, REQ-F-001 | Clearwater, Qlik Sense | Data analysis and reporting |
| **CFO / Finance** | Post-MVP billing features | REQ-F-007 (Post-MVP) | MS Dynamics Finance (Post-MVP) | Not in MVP scope |

---

## Business Objectives to Requirements Mapping

| Business Objective | Success Metric | Related Requirements | MVP Target | Post-MVP Target |
|-------------------|----------------|---------------------|-----------|----------------|
| **Reduce Mandate Onboarding Cycle Time** | ≤ 30 days (25% reduction from 40+ days) | REQ-F-003, REQ-I-002 | Tracking dashboard operational | 30-day target achieved (Q1 2026) |
| **Automate Report Generation** | 90% of reports in < 5 minutes | REQ-F-005, REQ-I-001 | Test SSO/integration only | Full automation (H1 2026) |
| **Improve Data Refresh SLA** | 99% on-time by 6:00 AM HKT | REQ-P-003, REQ-I-001 | 99% target by end of MVP pilot | Sustained 99%+ compliance |
| **Increase User Adoption** | 80% of target users active within 2 months | REQ-U-001, REQ-U-002, REQ-U-003 | Pilot user activation tracking | 80% adoption (Q1 2026) |
| **Enhance System Reliability** | 99.5% portal uptime SLA | REQ-R-001, REQ-R-002, REQ-R-003 | Monitoring and DR in place | Sustained 99.5%+ uptime |
| **Ensure Regulatory Compliance** | Zero compliance violations | REQ-C-001, REQ-C-002, REQ-S-004 | Compliance controls implemented | Ongoing audit success |
| **Centralize Document Management** | Single document repository for all client files | REQ-F-002, REQ-I-003 | Read-only Seismic integration | Bi-directional sync (H1 2026) |

---

## Requirements Coverage Summary

### MVP Requirements Coverage

| Category | Total Requirements | MVP Scope | Post-MVP Scope | Not in Scope | Coverage % |
|----------|-------------------|-----------|----------------|--------------|-----------|
| **Functional Requirements** | 8 | 6 (partial on REQ-F-005) | 3 | 0 | 75% |
| **Integration Requirements** | 7 | 6 (limited scope on several) | 4 | 0 | 86% |
| **Performance Requirements** | 5 | 5 | 0 | 0 | 100% |
| **Usability Requirements** | 3 | 3 | 0 | 0 | 100% |
| **Security Requirements** | 4 | 4 (temporary auth in MVP) | 1 (full SSO) | 0 | 100% |
| **Compliance Requirements** | 2 | 2 | 0 | 0 | 100% |
| **Reliability Requirements** | 3 | 3 | 0 | 0 | 100% |
| **TOTAL** | **32** | **29** | **8** | **0** | **91%** |

### Requirements by Priority

| Priority | Count | MVP | Post-MVP | Notes |
|----------|-------|-----|----------|-------|
| **Must Have** | 22 | 19 | 3 | Blocking requirements for launch |
| **Critical** | 1 | 0 | 1 | REQ-F-007 (Fees & Billing) - Post-MVP Phase 1 |
| **Should Have** | 1 | 0 | 1 | REQ-F-008 (Notifications) - Post-MVP Phase 2 |
| **Could Have** | 0 | 0 | 0 | None identified |
| **Won't Have** | 0 | 0 | 0 | See Out of Scope section |

---

## Test Coverage Planning

### Test Case Summary by Requirement Category

| Category | Estimated Test Cases | Test Types | Test Environment | Estimated Effort (days) |
|----------|---------------------|------------|------------------|------------------------|
| **Functional** | 150 test cases | Unit, Integration, UAT | Dev, QA, UAT | 30 days |
| **Integration** | 100 test cases | Integration, End-to-End | QA, UAT | 25 days |
| **Performance** | 35 test cases | Load, Stress, Endurance | Performance Test Env | 15 days |
| **Security** | 40 test cases | Security scan, Penetration, Compliance | Security Test Env | 10 days |
| **Reliability** | 30 test cases | Failover, DR, Backup/Restore | DR Test Env | 10 days |
| **Usability** | 20 test cases | Usability, Accessibility, UI/UX | UAT | 5 days |
| **TOTAL** | **375 test cases** | Various | Multiple | **95 days** |

---

## Dependencies and Risks

### Critical Path Dependencies

| Dependency | Type | Affects Requirements | Risk Level | Mitigation | Owner |
|------------|------|---------------------|-----------|------------|-------|
| **Clearwater API availability** | External | REQ-I-001, REQ-F-004, REQ-F-005 | HIGH | Early vendor engagement; API specs by Month 1 | Wilson TAI |
| **Appian workflows ready** | External | REQ-I-002, REQ-F-003 | MEDIUM | Webhooks by Month 2; placeholder UI if delayed | Wilson TAI |
| **GCP hosting approval** | Internal | ALL (platform dependency) | HIGH | Security review in Month 1; approval by Q3 2025 | Siu Kit FONG |
| **HSBC SSO timeline** | Internal | REQ-I-006 (Post-MVP) | MEDIUM | Temporary credentials for MVP; escalate for Post-MVP | Siu Kit FONG |
| **User persona validation** | Internal | REQ-F-001, REQ-U-001 | MEDIUM | Interviews completed by Month 1 | Marvis Lau |

### Requirements at Risk

| Requirement | Risk Description | Impact | Probability | Mitigation | Status |
|-------------|------------------|--------|------------|------------|--------|
| REQ-P-003 | Clearwater cannot guarantee 99% on-time refresh by 6AM | HIGH | MEDIUM | Negotiate SLA; adjust target if needed | Open - requires vendor confirmation |
| REQ-I-002 | Appian webhooks not available by Month 2 | MEDIUM | LOW | Build placeholder dashboard; manual updates temporarily | Open - vendor coordination ongoing |
| REQ-F-005 | Clearwater SSO test integration more complex than anticipated | MEDIUM | MEDIUM | Allocate additional dev time; engage Clearwater support early | Open - technical feasibility TBD |
| REQ-R-002 | RTO/RPO targets conflict with tech doc (8h/4h vs 4h/1h) | MEDIUM | HIGH | **IMMEDIATE RESOLUTION REQUIRED** - align stakeholders on targets | **CRITICAL - conflicting specs** |

---

## Requirements Change Log

| Change ID | Date | Requirement(s) Affected | Change Description | Requested By | Approved By | Impact Assessment |
|-----------|------|------------------------|-------------------|--------------|-------------|------------------|
| CHG-001 | 2025-10-24 | REQ-F-005 | Clarified MVP scope is "test SSO only" not full reporting | Jason Morrissey | Edgar Gehringer | Scope reduction - reduces MVP effort |
| CHG-002 | 2025-10-24 | REQ-I-003 | Clarified MVP is read-only Seismic sync only | Jason Morrissey | Edgar Gehringer | Scope reduction - bi-directional deferred to Post-MVP |
| CHG-003 | 2025-10-24 | REQ-R-001 | Updated uptime SLA to 99.5% portal (from conflicting specs) | Jason Morrissey | Edgar Gehringer | Clarification - aligns with BRD |

---

## Assumptions Requiring Validation

| Assumption ID | Assumption | Related Requirements | Validation Method | Owner | Due Date | Status |
|---------------|-----------|---------------------|-------------------|-------|----------|--------|
| ASM-001 | Clearwater API supports minimum 500 requests/hour | REQ-I-001, REQ-P-003 | Vendor API documentation review | Wilson TAI | End of Month 1 | Open |
| ASM-002 | User personas will be finalized prior to MVP deployment | REQ-F-001, REQ-U-001 | User interviews (25-30 participants) | Marvis Lau | End of Month 1 | In Progress |
| ASM-003 | Appian workflows available for integration by Month 2 | REQ-I-002, REQ-F-003 | Vendor confirmation + technical readiness check | Wilson TAI | End of Month 2 | Open |
| ASM-004 | Seismic API supports read-only access with 2-second response | REQ-I-003, REQ-P-005 | API performance testing | Wilson TAI | End of Month 1 | Open |
| ASM-005 | GCP approved by HSBC IT Security by Q3 2025 | ALL (platform) | Security review submission + approval tracking | Siu Kit FONG | Q3 2025 | Open |
| ASM-006 | MS Dynamics integration deferred to Post-MVP | REQ-I-005, REQ-F-007 | Stakeholder confirmation | Jason Morrissey | Confirmed | Closed |
| ASM-007 | Qlik Sense licenses and embedding framework available | REQ-I-004, REQ-F-004 | License procurement + technical feasibility | Wilson TAI | End of Month 1 | Open |

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-25 | Claude Code | Initial Requirements Traceability Matrix created from client-portal-mvp.md v1.3 and mvp-scope-definition.md v1.0 |

---

## Related Documents

- **MVP Scope Definition:** `requirements/mvp-scope-definition.md`
- **Business Requirements:** `requirements/business-requirements/client-portal-mvp.md`
- **User Personas:** `requirements/business-requirements/user-personas-*.md`
- **Test Plan:** (to be created)
- **Implementation Plan:** (to be created)
- **Technology Architecture:** (to be aligned with RTM)
