---
confluence_page_id: "5308527"
confluence_url: "https://tech-synthesis.atlassian.net/spaces/HSBCHKCP/pages/5308527"
title: "02. Requirements"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 3
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-11-04T00:00:00Z"
---

# 2. REQUIREMENTS

**PDF Reference:** Section 2

## 2.1. Users

**PDF Reference:** Section 2.1

**Cross-Reference:** Detailed user personas documented in User Personas documentation.

**Summary of 5 Primary Personas:**

### 1. Portfolio Director / Head of Investments
- **Role:** Senior management, investment oversight
- **Access Level:** 🟡 All mandates, full reporting
- **Key Needs:** Real-time performance dashboards, risk analytics, board-ready reports
- **MVP Usage:** Dashboard viewing, report export

### 2. Operations Manager / Compliance Officer
- **Role:** Middle to senior management, operations/compliance
- **Access Level:** 🟡 Assigned mandates, audit tools
- **Key Needs:** Audit trails, compliance dashboards, SLA monitoring
- **MVP Usage:** Workflow tracking, compliance reporting

### 3. Client Relations Manager / Institutional Sales
- **Role:** Client-facing, sales/relationship management
- **Access Level:** 🟡 Assigned clients only
- **Key Needs:** HSBC-branded reports, document vault, real-time mandate status
- **MVP Usage:** Report generation, document access

### 4. Quantitative / Research Analyst
- **Role:** Individual contributor to senior analyst
- **Access Level:** 🟡 Assigned mandates, export capabilities
- **Key Needs:** Exportable datasets, API access, flexible dashboards
- **MVP Usage:** Data export, dashboard analysis

### 5. CFO / Finance Director
- **Role:** Senior management, finance department
- **Access Level:** 🟡 All mandates (summary view)
- **Key Needs:** Fee breakdowns (🔵 POST-MVP), forecasting tools, cost allocation
- **MVP Usage:** Financial dashboard viewing

## 2.2. User Stories

**PDF Reference:** Section 2.2 (25 detailed user stories in Gherkin format)

**Key User Story Categories:**

| Category | 🟢 MVP Stories | 🔵 POST-MVP Stories | PDF Reference |
|----------|---------------|-------------------|---------------|
| **Authentication & Authorization** | SSO login, MFA enrollment, session timeout, unauthorized access | Full HSBC SSO, advanced MFA | PDF Section 2.2.1 |
| **Dashboard & Analytics** | View KPI dashboard (mock data), filter by mandate, export PDF/Excel | Real-time data refresh, custom layouts | PDF Section 2.2.2 |
| **Document Management** | Upload documents, search/filter, view metadata | Bi-directional Seismic sync, version control | PDF Section 2.2.3 |
| **Mandate Onboarding** | View Gantt/Kanban (mock workflows), SLA monitoring | Real-time Appian webhooks, task reassignment | PDF Section 2.2.4 |
| **Reporting** | Basic Clearwater SSO test, report viewing | Ad-hoc builder, scheduling, automation | PDF Section 2.2.5 |
| **User Administration** | Manual provisioning UI, role assignment | HR system integration, automated lifecycle | PDF Section 2.2.6 |

## 2.3. Functional Requirements

**PDF Reference:** Section 2.3

### 2.3.1 Functional Requirements Matrix

| Req ID | Feature | 🟢 MVP Scope | 🔵 Post-MVP Scope | Priority | PDF Ref |
|--------|---------|-------------|------------------|----------|---------|
| **REQ-F-001** | Role-Based Access Control | Production-ready RBAC with 5 personas; temporary test credentials | Full HSBC SSO integration; HR system sync | Must Have | 2.3.1 |
| **REQ-F-002** | Document Upload & Classification | Upload to local storage; mock Seismic metadata | Bi-directional Seismic CMS sync | Must Have | 2.3.2 |

**🔴 HSBC Comment (Ronchy YUAN):** File upload specifications:
- **File Size Limit:** 🟢 MVP: 50MB per file; 🔵 Production: 100MB per file (configurable)
- **Batch Upload:** 🔵 POST-MVP only (up to 20 files simultaneously)
- **Supported File Types:** PDF, DOCX, XLSX, PPTX, MSG (email), PNG/JPG (images)
- **Naming Patterns:** Alphanumeric, hyphens, underscores; auto-sanitization of special characters
| **REQ-F-003** | Mandate Onboarding Tracking | Mock Appian UI with sample workflows | Live Appian webhook + REST API | Must Have | 2.3.3 |
| **REQ-F-004** | KPI Dashboard | Mock Qlik dashboards OR Qlik sandbox with mock data | Production Qlik Sense with live Clearwater data | Must Have | 2.3.4 |
| **REQ-F-005** | Client Report Generation | Clearwater SSO test; basic report viewing | Full reporting automation; FactSet integration | Must Have | 2.3.5 |
| **REQ-F-006** | User Administration | Manual user provisioning UI; mock HR API | Automated HR system integration (API/SFTP) | Must Have | 2.3.6 |
| **REQ-F-007** | Fees & Billing Calculation | OUT OF SCOPE | Full fee calculation; MS Dynamics Finance integration | Critical (Post-MVP) | 2.3.7 |
| **REQ-F-008** | Notification & Alert System | OUT OF SCOPE | Email/in-app notifications with escalation rules | Should Have (Post-MVP) | 2.3.8 |

## 2.4. Non-Functional Requirements

**PDF Reference:** Section 2.4

### 2.4.1 Performance Requirements

| Req ID | Metric | 🟢 MVP Target | 🔵 Production Target | PDF Ref |
|--------|--------|--------------|---------------------|---------|
| **REQ-P-001** | Dashboard Load Time | NOT APPLICABLE | ≤ 2 seconds (production) | 2.4.1.1 |
| **REQ-P-002** | Report Generation (Ad-hoc) | NOT APPLICABLE | < 5 minutes (production) | 2.4.1.2 |
| **REQ-P-002** | Report Generation (Standard) | NOT APPLICABLE | < 30 seconds (production) | 2.4.1.2 |
| **REQ-P-003** | Data Refresh SLA | **SIMULATED** | 99% by 6:00 AM HKT | 2.4.1.3 |
| **REQ-P-004** | Concurrent User Capacity | **20-30 users** | **200 concurrent users** | 2.4.1.4 |
| **REQ-P-004** | Report Processing Capacity | NOT APPLICABLE | 100 reports/minute | 2.4.1.4 |
| **REQ-P-005** | Document Search Performance | NOT APPLICABLE | < 2 seconds | 2.4.1.5 |

**🔴 HSBC Comment (Ronchy YUAN):** CI/CD Pipeline Recommendations:
- **Recommended Approach:** Jenkins Pipeline (CI) + Ansible (CD)
- **Rationale:** Reduces transition effort to HSBC environment following HSBC standards
- **MVP Implementation:** GitHub Actions acceptable for rapid development
- **Production Requirement:** Must migrate to Jenkins + Ansible before HSBC handover
- **Timeline:** Q1 2026 (during Post-MVP phase)

### 2.4.2 Usability Requirements

| Req ID | Metric | 🟡 BOTH MVP & Production | PDF Ref |
|--------|--------|-------------------------|---------|
| **REQ-U-001** | Primary Task Clicks | Maximum 3 clicks | 2.4.2.1 |
| **REQ-U-001** | Mobile Responsiveness | Tablet-optimized (phone POST-MVP) | 2.4.2.1 |
| **REQ-U-002** | Accessibility | WCAG 2.1 Level AA compliance | 2.4.2.2 |
| **REQ-U-003** | Design Standards | HSBC internal design system | 2.4.2.3 |

### 2.4.3 Security Requirements

| Req ID | Requirement | 🟢 MVP | 🔵 POST-MVP | PDF Ref |
|--------|-------------|--------|------------|---------|
| **REQ-S-001** | Authentication | **PRODUCTION-READY** MOck SSO pattern (temp credentials) | Full HSBC SSO with AD | 2.4.3.1 |
| **REQ-S-001** | MFA | OUT OF SCOPE | *TBC as part of HSBC SSO flow.* | 2.4.3.1 |
| **REQ-S-002** | Access Control | **PRODUCTION-READY** Mock RBAC; granular permissions | Same (no change) | 2.4.3.2 |
| **REQ-S-003** | Data Encryption | TLS 1.2+ in transit; AES-256 at rest | TLS 1.3; enhanced key mgmt | 2.4.3.3 |
| **REQ-S-004** | Audit Trail | **PRODUCTION-READY** logging; 7-year retention | Same (no change) | 2.4.3.4 |

**🚨 CRITICAL:** Security requirements marked PRODUCTION-READY must be implemented in MVP to avoid security debt.

### 2.4.4 Reliability Requirements

| Req ID | Metric | 🟢 MVP | 🔵 Production | PDF Ref |
|--------|--------|--------|--------------|---------|
| **REQ-R-001** | Portal Uptime SLA | Best effort (no SLA) | 99.5% (99.9% business hours) | 2.4.4.1 |
| **REQ-R-002** | RPO (Recovery Point) | Best effort (no SLA) | 4 hours | 2.4.4.2 |
| **REQ-R-002** | RTO (Recovery Time) | Best effort (no SLA) | 8 hours | 2.4.4.2 |
| **REQ-R-003** | Backup Frequency | NOT APPLICABLE | Daily incremental; weekly full | 2.4.4.3 |

## 2.5. Applicable Standards & Regulations

**PDF Reference:** Section 2.5

**🟡 BOTH MVP & Production:** Compliance requirements apply from day one.

| Regulation | Requirements | 🟢 MVP Implementation | 🔵 Production | PDF Ref |
|------------|--------------|---------------------|--------------|---------|
| **HKMA** | HK Monetary Authority guidelines | Production-ready architecture | Same + regulatory audits | 2.5.1 |
| **GDPR** | EU data protection | Data residency, consent mgmt, audit logs | + DPO processes, privacy assessments | 2.5.2 |
| **HSBC Policies** | Internal cybersecurity standards | Mock SSO, Mock RBAC, encryption, audit logging | + pen testing, security audits | 2.5.3 |

---

**Updated:** Based on HSBC feedback from Ronchy YUAN (2025-11-04)
- Added file upload specifications (size limits, batch support, file types)
- Added CI/CD pipeline recommendations (Jenkins + Ansible for production)
