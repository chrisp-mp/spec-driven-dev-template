---
confluence_page_id: "4554793"
confluence_url: "https://tech-synthesis.atlassian.net/spaces/HSBCHKCP/pages/4554793"
title: "Requirements"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 2
type: "page"
parent_id: "5210132"
last_synced: "2025-10-26T00:00:00Z"
---

# Requirements

This section contains the detailed functional and non-functional requirements for the HSBC Asset Management Client Portal.

## Requirements Overview

The portal requirements are organized into three main categories:

### 1. Functional Requirements

Core system functionality including:
- Role-Based Access Control
- Document Upload and Classification
- Mandate Onboarding Workflow Tracking
- KPI Dashboard with Embedded Analytics
- Client Report Generation
- User Administration
- Fees and Billing (Post-MVP)
- Notification and Alert System (Post-MVP)

[**View Functional Requirements →**](./functional-requirements.md)

### 2. Non-Functional Requirements

System quality attributes including:
- **Performance** - Dashboard load times, report generation, data refresh SLAs
- **Usability** - User experience design, accessibility, HSBC design standards
- **Security** - Authentication, authorization, data protection, audit trails
- **Compliance** - Regulatory compliance (GDPR, HKMA, MAS), data residency
- **Reliability** - System availability (99.5% uptime SLA), disaster recovery, backups

[**View Non-Functional Requirements →**](./non-functional-requirements.md)

### 3. Integration Requirements

External system connections including:
- Clearwater ETL Pipeline
- Appian Workflow Integration
- Seismic Document Management
- Qlik Sense Analytics Embedding
- MS Dynamics (CRM and Finance)
- HSBC SSO/MFA
- HSBC HR Systems

[**View Integration Requirements →**](./functional-requirements.md#integration-requirements)

---

## Requirements Summary

| Requirement Type | Count | Priority Distribution |
|------------------|-------|----------------------|
| Functional | 8 core + integrations | 6 Must Have, 2 Post-MVP Critical |
| Non-Functional | 15+ | All Must Have for MVP |
| Integration | 7 systems | 4 MVP, 3 Post-MVP |

---

## Requirements Traceability

All requirements in this section are:
- **Linked to User Personas** - Each requirement maps to specific user needs
- **Testable** - Acceptance criteria defined for validation
- **Prioritized** - Must Have (MVP) vs Post-MVP scope clearly identified
- **Traceable** - Version controlled and linked to Jira epics/stories

---

## Key MVP Requirements

### Must Have for MVP Launch (Q4 2025)

✅ **REQ-F-001:** Role-Based Access Control

✅ **REQ-F-002:** Document Upload and Classification (Seismic read-only)

✅ **REQ-F-003:** Mandate Onboarding Dashboard (Appian integration)

✅ **REQ-F-004:** KPI Dashboard (Qlik Sense embedded)

✅ **REQ-F-005:** Client Reporting (Clearwater test SSO only)

✅ **REQ-F-006:** User Administration

✅ **REQ-P-001 to REQ-P-005:** Performance requirements

✅ **REQ-S-001 to REQ-S-004:** Security requirements

✅ **REQ-R-001 to REQ-R-003:** Reliability requirements (99.5% uptime SLA)

### Post-MVP Critical (H1 2026)

🔄 **REQ-F-005:** Client Reporting - Full automation

🔄 **REQ-F-007:** Fees and Billing with approval workflows

🔄 **REQ-F-008:** Notification and Alert System

🔄 **REQ-I-003:** Seismic bi-directional sync

🔄 **REQ-I-005:** MS Dynamics CRM and Finance integration

---

## Related Pages

* **Functional Requirements** - Detailed functional specifications
* **Non-Functional Requirements** - Performance, security, compliance specs
* **User Personas** - User needs mapped to requirements
* **Use Cases** - Requirements validated through use case scenarios
* **Success Metrics** - KPIs for measuring requirement delivery
