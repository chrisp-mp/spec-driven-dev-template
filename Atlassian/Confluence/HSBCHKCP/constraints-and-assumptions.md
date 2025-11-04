---
confluence_page_id: "4522326"
confluence_url: "https://tech-synthesis.atlassian.net/spaces/HSBCHKCP/pages/4522326"
title: "Constraints and Assumptions"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 2
type: "page"
parent_id: "4587822"
last_synced: "2025-10-26T00:00:00Z"
---

# Constraints and Assumptions

## Constraints

### Technical Constraints

**TECH-C-001: Google Cloud Platform Hosting**
- **Constraint:** Must use Google Cloud Platform (GCP) for hosting
- **Impact:** Architecture decisions must align with GCP services
- **Future:** Migration to HSBC infrastructure post-MVP
- **Mitigation:** Design with cloud-agnostic patterns where possible

**TECH-C-002: No Source System Modifications**
- **Constraint:** Must integrate with existing vendor platforms without modification (Appian, Clearwater, Seismic, Qlik Sense, MS Dynamics)
- **Impact:** Integration limited to available APIs and supported methods
- **Mitigation:** Use wrapper services and transformation layers as needed

**TECH-C-003: Web-Based Only (MVP)**
- **Constraint:** Limited to web-based responsive design - no native mobile apps in MVP scope
- **Impact:** Mobile experience via responsive web only
- **Future:** Native mobile apps in post-MVP phases
- **Mitigation:** Ensure tablet-responsive design for mobile access

**TECH-C-004: SSO Integration Delayed**
- **Constraint:** SSO integration delayed to post-MVP due to HSBC security approval timelines
- **Impact:** MVP will use temporary credentials
- **Timeline:** Post-MVP (H1 2026)
- **Mitigation:** Implement temporary secure login with MFA for MVP pilot

---

### Business Constraints

**BUS-C-001: MVP Budget**
- **Constraint:** MVP budget [To be confirmed with sponsor]
- **Impact:** Scope must fit within approved budget
- **Mitigation:** Strict prioritization of Must Have vs Should Have features

**BUS-C-002: Firm MVP Timeline**
- **Constraint:** Must deliver MVP to pilot users by Q4 2025 (firm deadline)
- **Impact:** Schedule compression not possible; scope reduction required if delays occur
- **Rationale:** Year-end reporting period critical for business
- **Mitigation:** Parallel development tracks, strict change control

**BUS-C-003: Limited Pilot Scope**
- **Constraint:** Pilot limited to 50-75 users across Life and AM teams
- **Impact:** Feedback loop from limited user base
- **Mitigation:** Ensure pilot users represent diverse persona types

**BUS-C-004: No Operational Disruption**
- **Constraint:** Cannot disrupt existing operations during implementation
- **Impact:** Phased rollout required, parallel systems during transition
- **Mitigation:** Comprehensive testing, pilot before full rollout

---

### Resource Constraints

**RES-C-001: Development Team Size**
- **Constraint:** Development team size limited to vendor resources
- **Impact:** Parallelization limited by team capacity
- **Mitigation:** Prioritize critical path items, leverage automation

**RES-C-002: Stakeholder Availability**
- **Constraint:** HSBC stakeholder availability limited to weekly review meetings
- **Impact:** Decision velocity may be slower than ideal
- **Mitigation:** Batch decisions, empower working group for tactical decisions

**RES-C-003: UAT Window**
- **Constraint:** User acceptance testing window: 4 weeks in Q4 2025
- **Impact:** Must complete development by specific date to allow UAT
- **Mitigation:** Implement continuous testing throughout development

---

### Regulatory Constraints

**REG-C-001: Compliance from Day One**
- **Constraint:** Must comply with HKMA, MAS, and GDPR regulations from day one
- **Impact:** No shortcuts on security, audit, data protection
- **Mitigation:** Compliance review at each milestone

**REG-C-002: Data Residency**
- **Constraint:** Data residency requirements for EU and APAC clients
- **Impact:** Data storage and processing location restrictions
- **Mitigation:** GCP multi-region architecture with geographic controls

**REG-C-003: Audit Trail Retention**
- **Constraint:** Audit trail retention minimum 7 years
- **Impact:** Storage and archival costs
- **Mitigation:** Automated archival to cost-effective cold storage

---

## Assumptions

### Assumption 1: System Access

**Assumption:** HSBC AM stakeholders will provide timely access to existing systems (Clearwater, Appian, Seismic, Qlik Sense) for integration development

**Impact if Incorrect:** Integration delays could push MVP delivery into Q1 2026, missing business-critical year-end reporting period

**Validation Method:** Signed agreements from vendor teams for API access, test environments provisioned by end of Week 2

**Owner:** Jason Morrissey / Wilson TAI

**Status:** ⚠️ Not yet validated

---

### Assumption 2: Persona Finalization

**Assumption:** User personas and access roles will be finalized prior to MVP deployment

**Impact if Incorrect:** Rework of permissions model could delay deployment by 2-4 weeks, incomplete access controls create security risk

**Validation Method:** Persona workshops with business units completed by end of Month 1, sign-off from Edgar Gehringer and Marvis Lau

**Owner:** Marvis Lau

**Status:** ⚠️ Not yet validated

---

### Assumption 3: API Stability

**Assumption:** All vendor APIs (Clearwater, MS Dynamics, Seismic) will remain stable during development with backward compatibility maintained

**Impact if Incorrect:** Breaking API changes require rework of integrations, potentially 2-4 week delays per affected integration

**Validation Method:** Vendor roadmap reviews, API versioning guarantees in SLAs, change notification agreements

**Owner:** Wilson TAI

**Status:** ⚠️ Not yet validated

---

### Assumption 4: Pilot User Availability

**Assumption:** Pilot users will be available for testing and feedback during Q4 2025 UAT period

**Impact if Incorrect:** Insufficient testing coverage could lead to production issues, poor user experience damaging adoption

**Validation Method:** Pilot user commitments secured from Amalia Wong (Client Services), Joe Chan (Wholesale), Winky Leung (Life) by end of Month 2

**Owner:** Marvis Lau

**Status:** ⚠️ Not yet validated

---

### Assumption 5: GCP Infrastructure Approval

**Assumption:** Google Cloud Platform will meet HSBC security and compliance requirements for MVP pilot, with GCP hosting approved by HSBC IT Security by Q3 2025

**Impact if Incorrect:** Infrastructure changes required mid-project could add 4-8 weeks delay, budget overruns for rearchitecture

**Validation Method:** HSBC IT architecture review and approval from Siu Kit FONG by end of Month 1

**Owner:** Siu Kit FONG

**Status:** ⚠️ Not yet validated

---

### Assumption 6: Clearwater Data Quality

**Assumption:** Clearwater data quality sufficient for automated reporting without manual reconciliation

**Impact if Incorrect:** Manual data cleansing requirements would negate automation benefits, user satisfaction targets missed

**Validation Method:** Data quality audit of Clearwater extracts, validation rules implemented in ETL pipeline

**Owner:** Wilson TAI

**Status:** ⚠️ Not yet validated

---

### Assumption 7: Clearwater API Rate Limits

**Assumption:** Clearwater API can support minimum 500 requests/hour rate limit for portal operations

**Impact if Incorrect:** Performance degradation and data sync delays could impact user experience and SLA compliance

**Validation Method:** API rate limit testing during integration development, implement request queuing and caching strategies

**Owner:** Wilson TAI

**Status:** ⚠️ Not yet validated

---

## Assumptions Tracking

| Assumption | Owner | Validation Due | Status | Risk Level |
|------------|-------|----------------|--------|------------|
| System Access | Jason Morrissey | Week 2 | ⚠️ Pending | High |
| Persona Finalization | Marvis Lau | Month 1 | ⚠️ Pending | High |
| API Stability | Wilson TAI | Month 1 | ⚠️ Pending | Medium |
| Pilot User Availability | Marvis Lau | Month 2 | ⚠️ Pending | Medium |
| GCP Infrastructure | Siu Kit FONG | Month 1 | ⚠️ Pending | Very High |
| Clearwater Data Quality | Wilson TAI | Month 1 | ⚠️ Pending | High |
| API Rate Limits | Wilson TAI | Month 2 | ⚠️ Pending | Medium |

---

## Dependencies

### Dependency 1: Appian API Access

**Status:** Not Started

**Owner:** Appian vendor team / HSBC AM Operations

**Required By:** Month 2 for integration development

**Impact if Delayed:** Onboarding dashboard delays - Use placeholder UI with manual updates for MVP

---

### Dependency 2: Clearwater ETL Pipeline

**Status:** Not Started

**Owner:** Clearwater vendor team / HSBC AM Data team

**Required By:** Month 3 for dashboard data availability

**Impact if Delayed:** KPI dashboard and reporting accuracy - Establish nightly ETL fallback and manual override option

---

### Dependency 3: Clearwater API Rate Limits

**Status:** Not Started

**Owner:** Clearwater vendor / Wilson TAI

**Required By:** Month 2 for integration testing

**Impact if Delayed:** Performance degradation and data sync delays - Implement request queuing and caching; negotiate higher rate limits if needed

---

### Dependency 4: Seismic API Access

**Status:** Not Started

**Owner:** Seismic vendor team / HSBC AM Marketing

**Required By:** Month 2 for document inventory development

**Impact if Delayed:** Document inventory functionality - Use static document upload as interim solution

---

### Dependency 5: HSBC SSO Integration (Post-MVP)

**Status:** Not Started

**Owner:** HSBC IT Security / Siu Kit FONG

**Required By:** Q1 2026 for production rollout

**Impact if Delayed:** Security gaps; manual login workaround - Implement temporary login credentials for pilot users

---

### Dependency 6: GCP Infrastructure Provisioning

**Status:** Not Started

**Owner:** HSBC IT Infrastructure / Siu Kit FONG

**Required By:** Month 1 for development environment setup

**Impact if Delayed:** Development cannot start - Escalate immediately to executive leadership

---

### Dependency 7: User Persona Validation

**Status:** Not Started

**Owner:** Marvis Lau / Business unit leads

**Required By:** Month 1 for access control design

**Impact if Delayed:** Misaligned access controls and poor UX - Build flexible role mapping allowing post-launch adjustments

---

**Related Pages:**
- Risks and Mitigation
- Success Metrics
- Requirements
- Stakeholders
