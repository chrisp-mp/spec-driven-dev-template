# HSBC Client Portal - Technology Requirements (MVP → Production)

**Document Version:** 1.1
**Last Updated:** 2025-10-26
**Status:** Draft for Review
**Based On:**
- HSBC Client Portal Technology documentation MVP (final).pdf v1.0 (22 Oct 2025)
- mvp-scope-definition.md v2.0 (25 Oct 2025)
- technology-documentation-gap-analysis.md v1.0 (26 Oct 2025)

---

## Legend: Scope Badges

This document uses color-coded badges to clearly distinguish MVP scope from Post-MVP production scope:

- 🟢 **MVP** - In scope for Q4 2025 MVP delivery (pilot with 20-30 users, mock integrations)
- 🔵 **POST-MVP** - Post-MVP production implementation (Q1-Q2 2026, 200+ users, live integrations)
- 🟡 **BOTH** - Required in both MVP and Post-MVP phases
- 🔴 **DECISION NEEDED** - Requires stakeholder decision or confirmation

---

## 🚨 CRITICAL: MVP Mock Integration Approach

### ⚠️ FUNDAMENTAL DISTINCTION

**This document presents TWO implementation approaches:**

| Approach | Source | Users | Integrations | Timeline |
|----------|--------|-------|--------------|----------|
| **🟢 MVP APPROACH** | mvp-scope-definition.md | 20-30 pilot users | **MOCK** integrations (except SSO) | Q4 2025 |
| **🔵 PRODUCTION APPROACH** | Technology PDF | 200+ concurrent users | **LIVE** production integrations | Q1-Q2 2026 |

### MVP IS A UI/UX PROTOTYPE

From `mvp-scope-definition.md` (authoritative source):

> **MVP IS A UI/UX PROTOTYPE WITH MOCK INTEGRATIONS - NOT PRODUCTION SYSTEM INTEGRATION**

The MVP delivery will focus on:
- ✅ **UI Components & User Experience:** Building and validating the complete user interface
- ✅ **Mock Applications:** Embedding mock/simulated versions of integrated systems
- ✅ **Mock APIs & Data:** All backend integrations use simulated data, not live production systems
- ✅ **Production-Ready Patterns:** SSO and RBAC implementations must replicate production patterns exactly

### Exception: SSO & RBAC Must Be Production-Ready

While other integrations use mocks, the **authentication and authorization architecture** must:
- ✅ Replicate the exact production SSO pattern
- ✅ Implement production-grade RBAC (role-based access control)
- ✅ Use the same authentication flows as production (even if with test/temporary credentials)
- ✅ Support seamless transition to production SSO in Post-MVP

**Rationale:** Security architecture cannot be "mocked" - it must be production-ready from day one to avoid security debt and re-architecture in Post-MVP.

---

# Table of Contents

**Note:** This document follows the exact structure of "HSBC Client Portal Technology documentation MVP (final).pdf" for easy cross-reference.

## [1. SERVICE OVERVIEW](#1-service-overview)
- [1.1. Service Details](#11-service-details)
- [1.2. Design History & Phases](#12-design-history--phases)

## [2. REQUIREMENTS](#2-requirements)
- [2.1. Users](#21-users)
- [2.2. User Stories](#22-user-stories)
- [2.3. Functional Requirements](#23-functional-requirements)
- [2.4. Non-Functional Requirements](#24-non-functional-requirements)
- [2.5. Applicable Standards & Regulations](#25-applicable-standards--regulations)

## [3. ASSUMPTIONS, RISKS, ISSUES & DECISIONS](#3-assumptions-risks-issues--decisions)
- [3.1. Assumptions, Constraints & Dependencies](#31-assumptions-constraints--dependencies)
- [3.2. Design Decisions](#32-design-decisions)
- [3.3. Key Design Decisions & Architecture Principles](#33-key-design-decisions--architecture-principles)

## [4. BUSINESS ARCHITECTURE](#4-business-architecture)
- [4.1. Core Business Capabilities](#41-core-business-capabilities)
- [4.2. Key Business Services & Integrations](#42-key-business-services--integrations)

## [5. APPLICATION (LOGICAL) ARCHITECTURE](#5-application-logical-architecture)
- [5.1. Logical Application Architecture](#51-logical-application-architecture)
- [5.2. Application Technology (Toolbox) Viewpoint](#52-application-technology-toolbox-viewpoint)
- [5.3. Application Architecture Workload](#53-application-architecture-workload)
- [5.4. Sequence Flows](#54-sequence-flows)
- [5.5. Integration Interface Scenarios](#55-integration-interface-scenarios)
- [5.6. Containerization](#56-containerization)
- [5.7. Non-Functional Architecture](#57-non-functional-architecture)
- [5.8. Application Design Patterns & Associated Tooling](#58-application-design-patterns--associated-tooling)

## [6. DATA ARCHITECTURE](#6-data-architecture)
- [6.1. Data Scope](#61-data-scope)
- [6.2. External Interfaces: Data Sourcing & Egress Design](#62-external-interfaces-data-sourcing--egress-design)
- [6.3. Data Store Components](#63-data-store-components)
- [6.4. Data Flows & Processing](#64-data-flows--processing)
- [6.5. Data Flow Diagram](#65-data-flow-diagram)
- [6.6. Database & Storage Design Patterns](#66-database--storage-design-patterns)
- [6.7. Data Quality & Data Integrity Requirements](#67-data-quality--data-integrity-requirements)
- [6.8. Data Consumption Scenarios & Components](#68-data-consumption-scenarios--components)
- [6.9. Test Data Strategy](#69-test-data-strategy)
- [6.10. Data Migration Strategy](#610-data-migration-strategy)

## [7. INFRASTRUCTURE (PHYSICAL) ARCHITECTURE](#7-infrastructure-physical-architecture)
- [7.1. Technology Selection](#71-technology-selection)
- [7.2. Environments & Hosting](#72-environments--hosting)
- [7.3. Infrastructure Solution Design](#73-infrastructure-solution-design)
- [7.4. Scalability](#74-scalability)
- [7.5. Availability & Recovery](#75-availability--recovery)

## [8. SECURITY ARCHITECTURE](#8-security-architecture)
- [8.1. Core Security Approach](#81-core-security-approach)
- [8.2. Threat Model](#82-threat-model)
- [8.3. Security Solution Design](#83-security-solution-design)
- [8.4. Security Patterns](#84-security-patterns)

## [9. REFERENCE ARCHITECTURE](#9-reference-architecture)

## [DETAILED TECHNICAL SPECIFICATIONS](#detailed-technical-specifications)
- [Security Requirements](#security-requirements)
- [API Integrations](#api-integrations)
- [Cloud Infrastructure (GCP)](#cloud-infrastructure-gcp)
- [Data Architecture](#data-architecture-detailed)
- [Non-Functional Requirements](#non-functional-requirements-detailed)
- [System Architecture](#system-architecture)

## [DECISION LOG](#decision-log)

---

# 1. SERVICE OVERVIEW

**PDF Reference:** Section 1

## 1.1. Service Details

**PDF Reference:** Section 1.1

The HSBC Asset Management Client Portal is a unified, cloud-native platform designed to transform fragmented client servicing and reporting infrastructure by centralizing mandate onboarding, reporting, document management, and performance tracking into a secure, scalable solution.

**🟢 MVP Scope (Q4 2025):**
- UI/UX prototype with 20-30 pilot users
- Mock integrations for Clearwater, Appian, Seismic, Qlik Sense
- Production-ready SSO and RBAC
- Hosted on Google Cloud Platform (GCP)
- Validates user workflows and interface design
- Budget: ~$500-1,000/month infrastructure

**🔵 Post-MVP Scope (Q1-Q2 2026):**
- Production deployment with 200+ concurrent users
- Live integrations to all backend systems
- Full feature set including fees/billing, notifications
- Scalability hardening and performance optimization
- Potential migration to HSBC on-premise infrastructure
- Budget: ~$5,000-8,000/month infrastructure

**Service Objectives:**
- Reduce mandate onboarding time by 25% (40+ days → ≤30 days)
- Enable self-service report generation in <5 minutes
- Achieve 99.5% portal uptime SLA (production)
- Support 80% user adoption within 60 days of launch
- Maintain comprehensive audit trail (7-year retention)

## 1.2. Design History & Phases

**PDF Reference:** Section 1.2

**🔴 DECISION:** Refer to `client-portal-mvp.md` "Problem Statement" section for business context and design history to avoid duplication.

**Phase Timeline:**

| Phase | Timeline | Scope | Users | Integrations |
|-------|----------|-------|-------|--------------|
| **Phase 1: MVP** | Q4 2025 | UI/UX prototype | 20-30 pilot | Mock (except SSO/RBAC) |
| **Phase 2: Production** | Q1-Q2 2026 | Live system | 200+ concurrent | Full production integrations |
| **Phase 3: Enhancement** | H2 2026+ | Advanced features | Enterprise-wide | Additional systems |

---

# 2. REQUIREMENTS

**PDF Reference:** Section 2

## 2.1. Users

**PDF Reference:** Section 2.1

**Cross-Reference:** Detailed user personas documented in:
- `requirements/business-requirements/user-personas-am.md` - HSBC AM Internal Staff (5 personas)
- `requirements/business-requirements/user-personas-life.md` - HSBC Life Insurance Team
- `requirements/business-requirements/user-personas-wpb.md` - HSBC WPB Team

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

**Full Persona Details:** See referenced persona documents for complete user journeys, pain points, and feature priorities.

## 2.2. User Stories

**PDF Reference:** Section 2.2 (25 detailed user stories in Gherkin format)

**Cross-Reference:** The PDF contains 25 detailed user stories in Gherkin (Given/When/Then) format. For business-level use cases, see `client-portal-mvp.md` Section "Use Cases".

**Key User Story Categories:**

| Category | 🟢 MVP Stories | 🔵 POST-MVP Stories | PDF Reference |
|----------|---------------|-------------------|---------------|
| **Authentication & Authorization** | SSO login, MFA enrollment, session timeout, unauthorized access | Full HSBC SSO, advanced MFA | PDF Section 2.2.1 |
| **Dashboard & Analytics** | View KPI dashboard (mock data), filter by mandate, export PDF/Excel | Real-time data refresh, custom layouts | PDF Section 2.2.2 |
| **Document Management** | Upload documents, search/filter, view metadata | Bi-directional Seismic sync, version control | PDF Section 2.2.3 |
| **Mandate Onboarding** | View Gantt/Kanban (mock workflows), SLA monitoring | Real-time Appian webhooks, task reassignment | PDF Section 2.2.4 |
| **Reporting** | Basic Clearwater SSO test, report viewing | Ad-hoc builder, scheduling, automation | PDF Section 2.2.5 |
| **User Administration** | Manual provisioning UI, role assignment | HR system integration, automated lifecycle | PDF Section 2.2.6 |

**Full Gherkin Stories:** See PDF Section 2.2 for complete Given/When/Then scenarios.

## 2.3. Functional Requirements

**PDF Reference:** Section 2.3

**Cross-Reference:** Business-level functional requirements documented in `client-portal-mvp.md` Section "Functional Requirements". This section provides technical implementation specifications.

### 2.3.1 Functional Requirements Matrix

| Req ID | Feature | 🟢 MVP Scope | 🔵 Post-MVP Scope | Priority | PDF Ref |
|--------|---------|-------------|------------------|----------|---------|
| **REQ-F-001** | Role-Based Access Control | Production-ready RBAC with 5 personas; temporary test credentials | Full HSBC SSO integration; HR system sync | Must Have | 2.3.1 |
| **REQ-F-002** | Document Upload & Classification | Upload to local storage; mock Seismic metadata | Bi-directional Seismic CMS sync | Must Have | 2.3.2 |

**🔴 COMMENT (Ronchy YUAN):** File upload specifications need clarification:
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

**Detailed Requirements:** See `client-portal-mvp.md` Section "Functional Requirements" for acceptance criteria and rationale.

## 2.4. Non-Functional Requirements

**PDF Reference:** Section 2.4

### 2.4.1 Performance Requirements

| Req ID | Metric | 🟢 MVP Target | 🔵 Production Target | PDF Ref |
|--------|--------|--------------|---------------------|---------|
| **REQ-P-001** | Dashboard Load Time | ≤ 3 seconds (mock data) | ≤ 2 seconds (production) | 2.4.1.1 |
| **REQ-P-002** | Report Generation (Ad-hoc) | < 5 minutes (mock) | < 5 minutes (production) | 2.4.1.2 |
| **REQ-P-002** | Report Generation (Standard) | < 30 seconds (mock) | < 30 seconds (production) | 2.4.1.2 |
| **REQ-P-003** | Data Refresh SLA | **SIMULATED** | 99% by 6:00 AM HKT | 2.4.1.3 |
| **REQ-P-004** | Concurrent User Capacity | **20-30 users** | **200 concurrent users** | 2.4.1.4 |
| **REQ-P-004** | Report Processing Capacity | 10-20 reports/min | 100 reports/minute | 2.4.1.4 |
| **REQ-P-005** | Document Search Performance | < 2 seconds | < 2 seconds | 2.4.1.5 |

**🔴 CONFLICT RESOLUTION:**
- **PDF:** Dashboard load time < 2 seconds
- **mvp-scope-definition.md:** < 3 seconds for MVP
- **Recommendation:** Use 3s for MVP (realistic with mock data), 2s for production

**🔴 COMMENT (Ronchy YUAN):** CI/CD Pipeline Recommendations:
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
| **REQ-S-001** | Authentication | **PRODUCTION-READY** SSO pattern (temp credentials) | Full HSBC SSO with AD | 2.4.3.1 |
| **REQ-S-001** | MFA | MFA for sensitive operations | Full MFA integration | 2.4.3.1 |
| **REQ-S-002** | Access Control | **PRODUCTION-READY** RBAC; granular permissions | Same (no change) | 2.4.3.2 |
| **REQ-S-003** | Data Encryption | TLS 1.2+ in transit; AES-256 at rest | TLS 1.3; enhanced key mgmt | 2.4.3.3 |
| **REQ-S-004** | Audit Trail | **PRODUCTION-READY** logging; 7-year retention | Same (no change) | 2.4.3.4 |

**🚨 CRITICAL:** Security requirements marked PRODUCTION-READY must be implemented in MVP to avoid security debt.

### 2.4.4 Reliability Requirements

| Req ID | Metric | 🟢 MVP | 🔵 Production | PDF Ref |
|--------|--------|--------|--------------|---------|
| **REQ-R-001** | Portal Uptime SLA | Best effort (no SLA) | 99.5% (99.9% business hours) | 2.4.4.1 |
| **REQ-R-002** | RPO (Recovery Point) | 24 hours | 4 hours | 2.4.4.2 |
| **REQ-R-002** | RTO (Recovery Time) | 24 hours | 8 hours | 2.4.4.2 |
| **REQ-R-003** | Backup Frequency | Weekly | Daily incremental; weekly full | 2.4.4.3 |

**🔴 COMMENT (Ronchy YUAN):** GCP Database Backup & DR Clarification:
- **MVP Backups:** Cloud SQL automated backups (weekly, 7-day retention)
- **Production Backups:** Cloud SQL automated backups (daily, 30-day retention) + Point-in-Time Recovery (PITR)
- **Near Point of Failure:** GCP multi-zone HA provides automatic failover within same region (typically <2 minutes recovery)
- **Assumption:** GCP hosting approved by HSBC IT Security (see DEC-002)

## 2.5. Applicable Standards & Regulations

**PDF Reference:** Section 2.5

**🟡 BOTH MVP & Production:** Compliance requirements apply from day one.

| Regulation | Requirements | 🟢 MVP Implementation | 🔵 Production | PDF Ref |
|------------|--------------|---------------------|--------------|---------|
| **HKMA** | HK Monetary Authority guidelines | Production-ready architecture | Same + regulatory audits | 2.5.1 |
| **GDPR** | EU data protection | Data residency, consent mgmt, audit logs | + DPO processes, privacy assessments | 2.5.2 |
| **HSBC Policies** | Internal cybersecurity standards | SSO, RBAC, encryption, audit logging | + pen testing, security audits | 2.5.3 |

---

# 3. ASSUMPTIONS, RISKS, ISSUES & DECISIONS

**PDF Reference:** Section 3

## 3.1. Assumptions, Constraints & Dependencies

**PDF Reference:** Section 3.1

**Cross-Reference:** See `client-portal-mvp.md` Section "Constraints and Assumptions" for business-level assumptions.

### 3.1.1 Technical Assumptions

| # | Assumption | Impact if Incorrect | Validation Owner | PDF Ref |
|---|------------|---------------------|------------------|---------|
| 1 | Clearwater API supports minimum 500 requests/hour | Integration delays; MVP timeline risk | Wilson TAI | 3.1.1 |
| 2 | GCP approved by HSBC IT Security by Q3 2025 | Platform change mid-project; timeline impact | Siu Kit FONG | 3.1.2 |
| 3 | Production API access granted Q1 2026 (post-MVP) | Confirms mock approach for MVP | Wilson TAI / Vendors | 3.1.3 |
| 4 | SSO provider decision made by end of Week 2 | Blocks MVP development | Siu Kit FONG | 3.1.4 |
| 5 | **No big data usage required** (🔴 Comment: Ronchy YUAN) | Need to add BigQuery for analytics; cost/complexity increase | Wilson TAI / HSBC AM | 3.1.5 |

**🔴 COMMENT (Ronchy YUAN):** BigQuery Assumption - The app assumes no dependency on big data usage. If big data analytics are required, consider including BigQuery in the architecture.

### 3.1.2 Technical Constraints

**🟢 MVP Constraints:**
- Hosting Platform: Must use GCP (HSBC on-premise is POST-MVP)
- Interface: Web-based responsive design only (no native mobile apps)
- Authentication: Temporary credentials for pilot (full SSO is POST-MVP)
- User Capacity: 20-30 pilot users maximum

**🔵 POST-MVP Constraints:**
- Regulatory: HKMA, MAS, GDPR compliance from day one
- Data Residency: HK/Singapore for APAC; separate EU if needed
- Audit Trail: 7-year retention minimum

### 3.1.3 Dependencies

**🔴 CRITICAL DEPENDENCIES (Blocking MVP):**

| Dependency | Required By | Owner | Status | PDF Ref |
|------------|-------------|-------|--------|---------|
| SSO Provider Decision (Okta vs ADFS) | End of Week 2 | Siu Kit FONG | 🔴 OPEN | 3.1.3.1 |
| GCP Hosting Approval | End of Week 2 | Siu Kit FONG | 🔴 OPEN | 3.1.3.2 |
| Qlik Implementation Approach | End of Month 1 | Wilson TAI | 🔴 OPEN | 3.1.3.3 |

## 3.2. Design Decisions

**PDF Reference:** Section 3.2

See Section "DECISION LOG" at end of document for comprehensive decision tracking.

## 3.3. Key Design Decisions & Architecture Principles

**PDF Reference:** Section 3.3

### 3.3.1 Architecture Principles

**🟡 BOTH MVP & Production:**

1. **Security by Design:** Production-ready SSO/RBAC from MVP
2. **Mock-to-Production Transition:** Architecture allows switching mock→live with config change
3. **API Abstraction:** UI components call through abstraction layer
4. **Scalability Ready:** MVP architecture can scale to production (200 users)
5. **Cloud-Native:** Leverage GCP managed services
6. **DevOps Automation:** CI/CD pipeline from day one

### 3.3.2 Key Design Decisions

**🔴 DECISION NEEDED: Architecture Complexity**

| Decision | 🟢 MVP Recommendation | 🔵 Production Approach | PDF Ref |
|----------|---------------------|----------------------|---------|
| **Backend Architecture** | Simplified BFF (Backend-for-Frontend) | Microservices + API Gateway (Kong) | 3.3.2.1 |
| **Caching** | Optional Redis (or in-memory) | Redis HA cluster | 3.3.2.2 |
| **Deployment** | Cloud Run rolling deployment | Blue-Green with CAB approval | 3.3.2.3 |
| **Monitoring** | GCP Monitoring (free) | Datadog OR GCP enhanced | 3.3.2.4 |

**Rationale:** Simplified MVP architecture appropriate for 20-30 users with mock integrations. Production microservices needed for 200+ users with live integrations.

---

# 4. BUSINESS ARCHITECTURE

**PDF Reference:** Section 4

## 4.1. Core Business Capabilities

**PDF Reference:** Section 4.1

**Cross-Reference:** See `client-portal-mvp.md` for business context. This section focuses on technical capabilities.

**Core Capabilities Enabled:**

| Capability | 🟢 MVP | 🔵 POST-MVP | PDF Ref |
|------------|--------|------------|---------|
| **Client Servicing** | Mock portfolio/document viewing | Live client data access | 4.1.1 |
| **Reporting & Analytics** | Mock dashboards & reports | Real-time analytics, ad-hoc reporting | 4.1.2 |
| **Workflow Management** | Mock onboarding tracking | Live workflow orchestration | 4.1.3 |
| **Document Management** | Mock repository with search | CMS integration with version control | 4.1.4 |
| **User & Access Management** | Production-ready RBAC | + Automated HR provisioning | 4.1.5 |
| **Billing & Finance** | OUT OF SCOPE | Fee calculation & invoicing | 4.1.6 |

## 4.2. Key Business Services & Integrations

**PDF Reference:** Section 4.2

### 4.2.1 Integration Summary

| System | Business Purpose | 🟢 MVP Approach | 🔵 POST-MVP | PDF Ref |
|--------|-----------------|----------------|------------|---------|
| **Clearwater Analytics** | Portfolio data, AUM, performance | Mock REST API | Live REST API + daily ETL | 4.2.1 |
| **Appian BPM** | Mandate onboarding workflows | Mock UI components | Live webhook + REST API | 4.2.2 |
| **Seismic CMS** | Document management | Mock repository (GCS) | Live REST API (read-only → bi-dir) | 4.2.3 |
| **Qlik Sense** | Analytics dashboards | Mock dashboards OR sandbox | Production Qlik with live data | 4.2.4 |
| **MS Dynamics CRM** | Client relationship data | OUT OF SCOPE | Live REST API + OAuth 2.0 | 4.2.5 |
| **MS Dynamics Finance** | Billing and invoicing | OUT OF SCOPE | Live REST API + OAuth 2.0 | 4.2.6 |
| **HSBC SSO/MFA** | Authentication | **PRODUCTION-PATTERN** (temp creds) | Full enterprise SSO (SAML/OAuth) | 4.2.7 |
| **HSBC HR System** | User provisioning | Mock API (manual admin UI) | Live API or SFTP | 4.2.8 |

**Full Integration Specifications:** See Section 6.2 for detailed integration architecture.

---

# 5. APPLICATION (LOGICAL) ARCHITECTURE

**PDF Reference:** Section 5

## 5.1. Logical Application Architecture

**PDF Reference:** Section 5.1

### 5.1.1 MVP Architecture (🟢 Simplified)

**Recommendation:** Simplified Backend-for-Frontend (BFF) approach for MVP

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React 18.x)                   │
│  - Material-UI components                                   │
│  - React Query for state management                         │
│  - Mock UI components for Appian workflows                  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
┌─────────────────────────────────────────────────────────────┐
│              Backend-for-Frontend (BFF) - Node.js           │
│  - Express 4.x REST API                                     │
│  - Authentication middleware (SSO pattern)                  │
│  - RBAC enforcement                                         │
│  - Session management                                       │
└───┬─────────────┬─────────────┬──────────────┬─────────────┘
    │             │             │              │
    ↓             ↓             ↓              ↓
┌─────────┐  ┌──────────┐  ┌────────────┐  ┌────────────────┐
│  Mock   │  │  Mock    │  │  Mock      │  │  Production    │
│Clearwater│  │ Appian  │  │  Seismic   │  │  SSO/RBAC      │
│   API   │  │   UI    │  │    API     │  │  (Okta/ADFS)   │
└─────────┘  └──────────┘  └────────────┘  └────────────────┘
     │              │              │               │
     ↓              ↓              ↓               ↓
┌──────────────────────────────────────────────────────────────┐
│         PostgreSQL 15.x (Application Database)               │
│  - User accounts and roles                                   │
│  - Mock portfolio/workflow/document data                     │
│  - Audit logs                                                │
└──────────────────────────────────────────────────────────────┘
```

**MVP Rationale:**
- Monolithic BFF acceptable for 20-30 users
- No need for Kong API Gateway with mock integrations
- Simpler deployment and debugging
- Faster development timeline
- Can scale to production with refactoring

### 5.1.2 Production Architecture (🔵 Microservices)

**PDF Detailed Diagrams:** See PDF Section 5.1 for complete architecture diagrams

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React 18.x)                   │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
┌─────────────────────────────────────────────────────────────┐
│              API Gateway (Kong 3.x)                         │
│  - Rate limiting, authentication, routing                   │
└───┬─────────────┬─────────────┬──────────────┬─────────────┘
    │             │             │              │
    ↓             ↓             ↓              ↓
┌──────────┐  ┌───────────┐  ┌────────────┐  ┌─────────────┐
│  Auth    │  │ Portfolio │  │ Document   │  │ Reporting   │
│ Service  │  │  Service  │  │  Service   │  │  Service    │
└────┬─────┘  └──────┬────┘  └──────┬─────┘  └──────┬──────┘
     │               │              │              │
     ↓               ↓              ↓              ↓
┌─────────┐  ┌──────────────┐  ┌─────────────┐  ┌──────────┐
│  HSBC   │  │  Clearwater  │  │  Seismic    │  │  Qlik    │
│   SSO   │  │  Analytics   │  │    CMS      │  │  Sense   │
└─────────┘  └──────────────┘  └─────────────┘  └──────────┘
```

**Production Rationale:**
- Supports 200+ concurrent users
- Microservices enable independent scaling
- Service-specific caching strategies
- Better fault isolation
- API Gateway for security, rate limiting, routing

**🔴 DECISION REQUIRED:** Approve simplified MVP architecture or build production from start?

**Recommendation:** Start with simplified BFF for MVP, refactor to microservices for production.

## 5.2. Application Technology (Toolbox) Viewpoint

**PDF Reference:** Section 5.2

### 5.2.1 Frontend Technology Stack

**🔴 COMMENT (Ronchy YUAN):** Technology version updates recommended to avoid violations:
- React 19.x (18.x ended active support by 2024)
- Next.js 16.x (14.x ended security support by Oct 2025) - if using Next.js
- Material-UI v7 (v5 no longer officially supported)
- PostgreSQL v17 (v15 reported as violation)

| Component | 🟡 BOTH MVP & Production | Version | Rationale | PDF Ref |
|-----------|-------------------------|---------|-----------|---------|
| **Framework** | React | 19.x ⚠️ | Component-based, HSBC familiarity; **Updated per HSBC recommendations** | 5.2.1.1 |
| **Language** | TypeScript | 5.x | Type safety, reduced runtime errors | 5.2.1.2 |
| **UI Library** | Material-UI (MUI) | 7.x ⚠️ | HSBC design system compatible; **Updated per HSBC recommendations** | 5.2.1.3 |
| **State Management** | React Query | 5.x | Server state, caching, auto-refetch | 5.2.1.4 |
| **Routing** | React Router | 6.x | Standard routing library | 5.2.1.5 |
| **Build Tool** | Vite | 5.x | Fast dev server, optimized builds | 5.2.1.6 |
| **HTTP Client** | Axios | 1.x | Interceptors for auth, error handling | 5.2.1.7 |
| **Form Management** | React Hook Form | 7.x | Performance, validation integration | 5.2.1.8 |
| **Validation** | Zod | 3.x | TypeScript-first schema validation | 5.2.1.9 |
| **Charts** | Chart.js / React-Chartjs-2 | Latest | For mock dashboards (if not Qlik) | 5.2.1.10 |
| **Date Handling** | date-fns | 3.x | Lightweight, tree-shakeable | 5.2.1.11 |

**🟢 MVP-Specific:**
- Mock UI components for Appian workflows (custom React)
- Embedded iframe for Qlik sandbox (Option B) or Chart.js (Option A)

**🔵 POST-MVP Additions:**
- Qlik Sense embedding framework (production)
- Real-time notifications (WebSocket client)
- Advanced charting (D3.js)

### 5.2.2 Backend Technology Stack

| Component | 🟡 BOTH MVP & Production | Version | Rationale | PDF Ref |
|-----------|-------------------------|---------|-----------|---------|
| **Runtime** | Node.js | 20.x LTS | Long-term support, HSBC standard | 5.2.2.1 |
| **Framework** | Express | 4.x | Mature, middleware ecosystem | 5.2.2.2 |
| **Language** | TypeScript | 5.x | Type safety across stack | 5.2.2.3 |
| **ORM** | Prisma | 5.x | Type-safe database client | 5.2.2.4 |
| **Authentication** | Passport.js | 0.7.x | SSO strategy support (OAuth, SAML) | 5.2.2.5 |
| **Validation** | Zod | 3.x | Shared schemas with frontend | 5.2.2.6 |
| **Logging** | Winston | 3.x | Structured logging, transports | 5.2.2.7 |
| **Testing** | Jest | 29.x | Unit and integration testing | 5.2.2.8 |
| **API Docs** | Swagger/OpenAPI | 3.x | Auto-generated docs, contract testing | 5.2.2.9 |

**🟢 MVP-Specific:**
- Mock API implementation for Clearwater, Appian, Seismic
- In-memory or Redis sessions (optional)

**🔵 POST-MVP Additions:**
- Kong API Gateway (optional)
- Message queue (Redis Pub/Sub or Cloud Pub/Sub)
- APM integration (Datadog)

### 5.2.3 Database & Caching

| Component | Technology | 🟢 MVP Spec | 🔵 Production Spec | PDF Ref |
|-----------|------------|-----------|------------------|---------|
| **Primary Database** | PostgreSQL | 17.x ⚠️ (Cloud SQL db-custom-1-3840) | 17.x ⚠️ (Cloud SQL db-custom-4-15360 + HA) | 5.2.3.1 |

**Note:** PostgreSQL version updated to 17.x per HSBC recommendations (v15 reported as violation)
| **Caching Layer** | Redis | 7.x (Optional - Basic tier 1GB) | 7.x (Memorystore Standard 5GB HA) | 5.2.3.2 |
| **Object Storage** | Google Cloud Storage | Standard class, 100GB | Multi-region, 1TB, versioning | 5.2.3.3 |

**🔴 DECISION NEEDED:** Include Redis for MVP or use in-memory sessions?

**Recommendation:** Start without Redis for MVP (use in-memory), add for UAT/Production.

## 5.3. Application Architecture Workload

**PDF Reference:** Section 5.3

**🟢 MVP Workload:**
- 20-30 concurrent users
- 10-20 reports/minute
- Dashboard loads: ~100 requests/hour
- Document searches: ~50 requests/hour
- Mock data queries (no external API load)

**🔵 Production Workload:**
- 200 concurrent users
- 100 reports/minute
- Dashboard loads: ~1,000 requests/hour
- Document searches: ~500 requests/hour
- Live API integrations (Clearwater, Appian, Seismic, Qlik)
- Batch ETL: Daily Clearwater refresh (6:00 AM HKT)

**Infrastructure Sizing:** See Section 7.3 for detailed compute/database specifications.

## 5.4. Sequence Flows

**PDF Reference:** Section 5.4

**🔴 DECISION:** Include sequence diagrams or reference PDF?

**Recommendation:** Reference PDF Section 5.4 for detailed sequence diagrams. Summarize key flows:

**Key Sequence Flows:**

1. **User Login (SSO)** - PDF 5.4.1
   - User → Portal → SSO Provider → Portal → Session created
   - 🟡 BOTH: Same flow (credentials differ MVP/Production)

2. **Dashboard Load** - PDF 5.4.2
   - User → Frontend → BFF → Mock/Live API → Database → Response
   - 🟢 MVP: Mock data from PostgreSQL
   - 🔵 Production: Live Clearwater API + PostgreSQL cache

3. **Report Generation** - PDF 5.4.3
   - User → Request report → BFF → Mock/Live data → PDF generation → Download
   - 🟢 MVP: Mock Clearwater data
   - 🔵 Production: Live Clearwater API

4. **Document Upload** - PDF 5.4.4
   - User → Upload → BFF → GCS storage → Metadata → PostgreSQL
   - 🟢 MVP: Direct to GCS, mock Seismic metadata
   - 🔵 Production: Seismic API integration

**Full Diagrams:** See PDF Section 5.4

## 5.5. Integration Interface Scenarios

**PDF Reference:** Section 5.5

See Section 6.2 "External Interfaces: Data Sourcing & Egress Design" for comprehensive integration architecture.

## 5.6. Containerization

**PDF Reference:** Section 5.6

**🟡 BOTH MVP & Production:** Same containerization approach

**🔴 COMMENT (Ronchy YUAN):** HSBC Approved Docker Images:
- **NodeJS Images:** Built on top of gcr-ubuntu-2404 with supported NodeJS v16, v18, v20, v22, v24
- **Base Image Recommendation:** Ubuntu 24.x (gcr-ubuntu-2404) - HSBC security approved
- **Rationale:** Reduces transition effort to HSBC AM IT by avoiding unexpected/unapproved components
- **Java/JDK:** If needed, use Azul Java (only JDK/JRE provider approved by HSBC)
  - Azuljava Images: Built on top of gcr-ubuntu-2404 with supported Azul Java v8, v11, v17, v21

**Container Strategy:**
```yaml
Frontend Container:
  - Base Image: HSBC approved node:20 on gcr-ubuntu-2404 ⚠️
  - Build: Vite production build
  - Runtime: nginx on Ubuntu 24.x serving static files
  - Size: ~50MB
  - Deployment: Cloud Run
  - Note: Use HSBC internal repository for production

Backend Container:
  - Base Image: HSBC approved node:20 on gcr-ubuntu-2404 ⚠️
  - Runtime: Node.js Express server
  - Size: ~150MB
  - Deployment: Cloud Run
  - Note: Use HSBC internal repository for production
```

**Note:** For MVP, standard node:20-alpine acceptable for rapid development. **Must migrate to HSBC approved images before production handover.**

**Container Registry:**
- Google Artifact Registry (gcr.io/{project})
- Image tags: {service}:{version}-{git-sha}
- Retention: 30 days (dev), 90 days (production)
- 🔵 Production: Image signing with Binary Authorization

**Docker Compose (Local Development):**
```yaml
version: '3.8'
services:
  frontend:
    build: ./frontend
    ports: ["3000:3000"]
  backend:
    build: ./backend
    ports: ["8080:8080"]
    environment:
      DATABASE_URL: "postgresql://..."
  postgres:
    image: postgres:15
    volumes: ["pgdata:/var/lib/postgresql/data"]
  redis: (optional for MVP)
    image: redis:7-alpine
```

## 5.7. Non-Functional Architecture

**PDF Reference:** Section 5.7

Cross-reference to Section 2.4 "Non-Functional Requirements" for detailed NFR specifications.

**Key Non-Functional Patterns:**

| Pattern | 🟢 MVP Implementation | 🔵 Production Implementation | PDF Ref |
|---------|---------------------|----------------------------|---------|
| **Caching** | Optional Redis or in-memory | Redis HA cluster with partitioning | 5.7.1 |
| **Rate Limiting** | Cloud Run default limits | API Gateway + custom limits per endpoint | 5.7.2 |
| **Circuit Breaker** | Basic timeout + retry (3 attempts) | Advanced circuit breaker pattern | 5.7.3 |
| **Health Checks** | HTTP /health endpoint | Multi-level health (DB, cache, external APIs) | 5.7.4 |
| **Logging** | Winston to GCP Logging | + Datadog APM, distributed tracing | 5.7.5 |
| **Monitoring** | GCP Monitoring (free tier) | Datadog OR GCP enhanced | 5.7.6 |

## 5.8. Application Design Patterns & Associated Tooling

**PDF Reference:** Section 5.8

**Design Patterns Used:**

| Pattern | Use Case | Implementation | PDF Ref |
|---------|----------|----------------|---------|
| **Backend-for-Frontend (BFF)** | 🟢 MVP backend | Express API serving React frontend | 5.8.1 |
| **Repository Pattern** | Data access abstraction | Prisma ORM with repository layer | 5.8.2 |
| **Factory Pattern** | Mock vs Production API switching | Config-driven factory for API clients | 5.8.3 |
| **Adapter Pattern** | External API integration | Adapters for Clearwater, Seismic, Qlik | 5.8.4 |
| **Observer Pattern** | Real-time updates | WebSocket for notifications (🔵 POST-MVP) | 5.8.5 |
| **Singleton Pattern** | Database connection pooling | Prisma client singleton | 5.8.6 |

**Associated Tooling:**

| Tool | Purpose | 🟢 MVP | 🔵 Production | PDF Ref |
|------|---------|--------|--------------|---------|
| **ESLint** | Code quality, linting | ✅ | ✅ | 5.8.7 |
| **Prettier** | Code formatting | ✅ | ✅ | 5.8.8 |
| **Jest** | Unit testing | ✅ | ✅ | 5.8.9 |
| **Playwright** | E2E testing | Optional | ✅ | 5.8.10 |
| **k6** | Load testing | Optional | ✅ | 5.8.11 |
| **Swagger** | API documentation | ✅ | ✅ | 5.8.12 |

**🔴 COMMENT (Ronchy YUAN):** Code Scanning & Security Requirements:

Code scanning is required by HSBC tools/environment. Issues must be fixed by vendor before AM IT can in-take the source code. This can be done after UAT (functional requirements) is signed off.

**Recommended Code Scanning Tools (keep found issues at 0):**

| Tool | Purpose | 🟢 MVP | 🔵 Production | HSBC Required |
|------|---------|--------|--------------|---------------|
| **SonarQube** | Code Quality | ✅ | ✅ | ✅ |
| **CK** | Code Metrics | ⚠️ Optional | ✅ | ✅ |
| **Checkmarx** | SAST (Static Application Security Testing) | ⚠️ Optional | ✅ | ✅ |
| **Invicti** | DAST (Dynamic Application Security Testing) | ❌ | ✅ | ✅ |
| **Quokka** | MAST (Mobile Application Security Testing) | ❌ | ⚠️ If mobile | ✅ |
| **Aquasec** | CONT (Container Security) | ⚠️ Optional | ✅ | ✅ |
| **SonarTypeIQ** | FOSS (Free and Open Source Software) | ✅ | ✅ | ✅ |

**Implementation Timeline:**
- **MVP (Q4 2025):** SonarQube + SonarTypeIQ minimum
- **Pre-Production (Q1 2026):** All required tools integrated, issues resolved to 0
- **Production Handover:** Full compliance audit, all findings remediated

**Integration Points:**
- CI/CD pipeline integration (Jenkins + Ansible for production)
- Automated scanning on every pull request
- Quality gates to prevent deployment of vulnerable code
- Regular scheduled scans (weekly for MVP, daily for production)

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
  Versioning: Enabled
  Lifecycle: Archive after 90 days
  CDN: Cloud CDN enabled
  Note: Using GCS Bucket for file storage and lifecycle management (per HSBC AM standard)

**🔴 COMMENT (Ronchy YUAN):** In HSBC AM, Bucket is the standard approach for handling file storage and managing file lifecycle.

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

# 7. INFRASTRUCTURE (PHYSICAL) ARCHITECTURE

**PDF Reference:** Section 7

## 7.1. Technology Selection

**PDF Reference:** Section 7.1

**🟢 MVP Technology Selection:**

| Category | Technology | Rationale | PDF Ref |
|----------|------------|-----------|---------|
| **Cloud Platform** | Google Cloud Platform (GCP) | Fast approval, managed services, cost-effective | 7.1.1 |
| **Compute** | Cloud Run | Serverless, auto-scaling, pay-per-use | 7.1.2 |
| **Database** | Cloud SQL (PostgreSQL 15.x) | Managed, auto-backups, HA option | 7.1.3 |
| **Storage** | Google Cloud Storage | Object storage, versioning, lifecycle mgmt | 7.1.4 |
| **Caching** | Memorystore (Redis) - Optional | Managed Redis, optional for MVP | 7.1.5 |
| **CDN** | None for MVP | Add Cloud CDN for production | 7.1.6 |
| **Load Balancer** | Cloud Load Balancer | HTTPS termination, health checks | 7.1.7 |

**🔵 Production Additions:**
- Cloud Armor (WAF)
- Cloud CDN
- Cloud KMS (customer-managed encryption keys)
- Multi-region deployment (🔴 TBC)

**🔴 DECISION NEEDED:** GCP Hosting Approval by end of Week 2 (Siu Kit FONG)

## 7.2. Environments & Hosting

**PDF Reference:** Section 7.2

| Environment | 🟢 MVP | 🔵 Production | Purpose | Users | Data | PDF Ref |
|-------------|--------|--------------|---------|-------|------|---------|
| **DEV** | ✅ | ✅ | Development & unit testing | 10 concurrent | Synthetic mock | 7.2.1 |
| **UAT** | ✅ | ✅ | User acceptance testing | 30 concurrent | Mock (MVP) / Anonymized (Prod) | 7.2.2 |
| **PREPROD** | ❌ | 🔴 **TBC** | Pre-production validation | 50 concurrent | Production-like | 7.2.3 |
| **PROD** | ❌ | ✅ | Production | 200 concurrent | Live customer data | 7.2.4 |

**🔴 DECISION NEEDED:** Is PREPROD environment required?
- **Impact:** $2-3k/month additional cost, deployment complexity
- **Recommendation:** Skip for MVP; add for production if CAB requires
- **Owner:** Siu Kit FONG / Edgar Gehringer

**MVP Environment Strategy:**
- DEV: Local + shared Cloud Run environment
- UAT: Pilot user testing (20-30 users)
- PROD: Not deployed until Post-MVP

**Production Environment Strategy:**
- DEV: Continuous integration
- UAT: Regression testing, user training
- PREPROD: Final validation (if approved)
- PROD: Live with 200+ users

## 7.3. Infrastructure Solution Design

**PDF Reference:** Section 7.3

### 7.3.1 MVP Infrastructure (🟢 Q4 2025)

**Compute:**
```yaml
Frontend (Cloud Run):
  Container: React SPA (nginx)
  Instances: 2-5 (auto-scale on CPU >60%)
  vCPU: 1 per instance
  Memory: 512MB per instance

Backend (Cloud Run):
  Container: Node.js Express API
  Instances: 2-5 (auto-scale on CPU >70%)
  vCPU: 2 per instance
  Memory: 2GB per instance
```

**Database:**
```yaml
Cloud SQL (PostgreSQL 15.x):
  Machine: db-custom-1-3840 (1 vCPU, 3.75GB RAM)
  Storage: 50GB SSD
  Backups: Weekly, 7-day retention
  HA: Not required for MVP
  Replicas: None
```

**Storage:**
```yaml
Google Cloud Storage:
  documents-mvp: 100GB, Standard class
  static-assets: 10GB, Standard class
  Versioning: Disabled
  Lifecycle: None
```

**Networking:**
```yaml
Load Balancer:
  Type: HTTPS Load Balancer
  SSL: Managed certificate (auto-renew)
  Health checks: HTTP /health
```

**Estimated MVP Cost:**
```
Compute (Cloud Run): $200-400/month
Database (Cloud SQL): $150-250/month
Storage (GCS): $10-20/month
Networking: $50-100/month
Logging/Monitoring: $50-100/month (free tier + overages)
Redis (if included): $50-100/month
----------------------------------------
TOTAL: $500-$1,000/month (DEV + UAT)
```

### 7.3.2 Production Infrastructure (🔵 Q1-Q2 2026)

**Compute:**
```yaml
Frontend (Cloud Run):
  Instances: 5-20 (auto-scale)
  vCPU: 2 per instance
  Memory: 1GB per instance

Backend (Cloud Run):
  Instances: 5-20 (auto-scale)
  vCPU: 4 per instance
  Memory: 4GB per instance
```

**Database:**
```yaml
Cloud SQL (PostgreSQL 15.x):
  Machine: db-custom-4-15360 (4 vCPU, 15GB RAM)
  Storage: 500GB SSD (auto-grow)
  Backups: Daily, 30-day retention
  HA: Multi-zone enabled
  Replicas: 2 read replicas
  PITR: Point-in-time recovery enabled
```

**Storage:**
```yaml
Google Cloud Storage:
  documents-prod: 1TB, Multi-region
  static-assets-prod: 100GB, Multi-region
  Versioning: Enabled
  Lifecycle: Archive after 90 days
  CDN: Cloud CDN enabled
```

**Security:**
```yaml
Cloud Armor (WAF):
  DDoS protection
  OWASP Top 10 rules
  Rate limiting per IP/endpoint
  Geo-restrictions (if required)

Cloud KMS:
  Database encryption keys (90-day rotation)
  Application secrets encryption
```

**Estimated Production Cost:**
```
Compute (Cloud Run): $1,500-2,500/month
Database (Cloud SQL HA + replicas): $1,200-1,800/month
Storage (GCS multi-region): $200-300/month
CDN (Cloud CDN): $100-200/month
Networking (LB + egress): $300-500/month
Cloud Armor (WAF): $200-300/month
Monitoring (Datadog OR GCP): $500-1,000/month
Logging & Audit: $200-300/month
Redis (Memorystore HA): $200-300/month
Backups: $100-200/month
----------------------------------------
TOTAL: $4,500-$7,100/month (all environments)
```

**📊 Aligns with PDF estimate of $5,000-8,000/month**

## 7.4. Scalability

**PDF Reference:** Section 7.4

**🟢 MVP Scalability:**
- Cloud Run auto-scaling (2-5 instances)
- Database: Single instance (1 vCPU) sufficient for 20-30 users
- Horizontal scaling capability built-in

**🔵 Production Scalability:**

| Component | Scaling Strategy | Target | PDF Ref |
|-----------|------------------|--------|---------|
| **Frontend** | Horizontal (Cloud Run) | 5-20 instances | 7.4.1 |
| **Backend** | Horizontal (Cloud Run) | 5-20 instances | 7.4.2 |
| **Database** | Vertical (4 vCPU) + Read Replicas (2) | 200 concurrent users | 7.4.3 |
| **Cache** | Redis Standard HA (5GB) | High throughput | 7.4.4 |
| **Storage** | Cloud Storage (auto-scale) | Unlimited | 7.4.5 |

**Load Testing Targets (Production):**
- 200 concurrent users (steady state)
- 300 concurrent users (peak/stress test)
- 100 reports/minute
- 24-hour endurance test

## 7.5. Availability & Recovery

**PDF Reference:** Section 7.5

### 7.5.1 Availability Targets

| Metric | 🟢 MVP | 🔵 Production | PDF Ref |
|--------|--------|--------------|---------|
| **Uptime SLA** | Best effort (no SLA) | 99.5% (99.9% business hours) | 7.5.1 |
| **Maintenance Windows** | As needed | Sundays 12AM-6AM HKT | 7.5.2 |
| **RTO** (Recovery Time) | 24 hours | 8 hours | 7.5.3 |
| **RPO** (Recovery Point) | 24 hours | 4 hours | 7.5.4 |

### 7.5.2 Backup Strategy

**🟢 MVP:**
- Cloud SQL: Weekly automated backups (7-day retention)
- Manual exports before major changes
- GCS: No versioning
- No cross-region replication

**🔵 Production:**
- Cloud SQL: Daily backups (30-day retention) + PITR
- GCS: Versioning enabled
- Cross-region backup replication (if multi-region approved)
- Quarterly DR drills

### 7.5.3 Disaster Recovery

**🔴 DECISION NEEDED:** Multi-Region Deployment

| Option | Infrastructure | Cost | PDF Ref |
|--------|---------------|------|---------|
| **Option A** | Single region (asia-east1 HK) + multi-zone HA | Base cost | 7.5.3.1 |
| **Option B** | Multi-region (asia-east1 + asia-southeast1) | ~2x cost | 7.5.3.2 |

**Recommendation:** Option A for MVP/initial production; evaluate Option B if business requires

**Owner:** Siu Kit FONG / Edgar Gehringer
**Deadline:** End of Month 1

---

# 8. SECURITY ARCHITECTURE

**PDF Reference:** Section 8

## 8.1. Core Security Approach

**PDF Reference:** Section 8.1

**🟡 BOTH MVP & Production:** Security principles from day one

**Security Principles:**
1. **Zero Trust:** All requests authenticated and authorized
2. **Defense in Depth:** Multiple layers of security controls
3. **Least Privilege:** Minimum necessary permissions
4. **Security by Design:** Requirements built into architecture from start
5. **Compliance First:** HKMA, GDPR, HSBC policies enforced

## 8.2. Threat Model

**PDF Reference:** Section 8.2

**STRIDE Threat Model Summary:**

| Threat | 🟢 MVP Mitigation | 🔵 Production Mitigation | PDF Ref |
|--------|------------------|-------------------------|---------|
| **Spoofing** | Production SSO + MFA | Same (no change) | 8.2.1 |
| **Tampering** | Input validation, HTTPS, signed tokens | + API request signing, checksums | 8.2.2 |
| **Repudiation** | Audit logging (7-year retention) | Same (no change) | 8.2.3 |
| **Info Disclosure** | TLS 1.2+, RBAC, data masking | TLS 1.3, field-level encryption, DLP | 8.2.4 |
| **Denial of Service** | Cloud Run auto-scale, rate limiting | + Cloud Armor WAF, advanced limits | 8.2.5 |
| **Elevation of Privilege** | Least privilege RBAC, permission checks | + Regular access reviews, alerts | 8.2.6 |

**Full STRIDE Analysis:** See PDF Section 8.2

## 8.3. Security Solution Design

**PDF Reference:** Section 8.3

### 8.3.1 Authentication & Authorization

**🔴 DECISION NEEDED:** SSO Provider (Okta vs ADFS) - CRITICAL, End of Week 2

| Provider | Pros | Cons | Status |
|----------|------|------|--------|
| **Okta** | SaaS, fast setup, good docs | Monthly license cost | 🔴 TBC |
| **ADFS** | HSBC standard, no extra license | Complex setup, HSBC IT dependency | 🔴 TBC |

**Authentication Flow:**
```
1. User → Portal
2. Portal → SSO (Okta/ADFS)
3. User → Credentials + MFA
4. SSO → Token (JWT/SAML)
5. Portal → Validate token → Session
6. User → Access based on RBAC
```

**Session Management:**
- Idle timeout: 30 minutes
- Absolute timeout: 8 hours
- 🟢 MVP: In-memory or Redis
- 🔵 Production: Redis HA

**MFA Requirements:**
- 🟡 BOTH: All logins (mandatory)
- 🔵 Production: Sensitive operations (document download, report gen, user admin)

**RBAC:**
- 🟡 BOTH: 5 personas with granular permissions
- Production-ready from MVP
- API-level enforcement
- Audit logging (all auth/authz events)

### 8.3.2 Network Security

**🟢 MVP:**
- Public internet → HTTPS Load Balancer
- Load Balancer → Cloud Run (internal)
- Cloud Run → Cloud SQL (private IP)
- TLS 1.2+ for all connections
- Managed SSL certificates

**🔵 Production:**
- + Cloud Armor WAF (DDoS, OWASP Top 10)
- + Rate limiting per IP
- + Geo-restrictions (if required - APAC only)
- + VPC Service Controls
- + VPN/Cloud Interconnect for HSBC on-premise

### 8.3.3 Data Protection

**Encryption:**

| Data State | 🟢 MVP | 🔵 Production | PDF Ref |
|------------|--------|--------------|---------|
| **In Transit** | TLS 1.2+ | TLS 1.3 | 8.3.3.1 |
| **At Rest (DB)** | AES-256 (GCP-managed keys) | AES-256 (customer-managed, 90-day rotation) | 8.3.3.2 |
| **At Rest (Storage)** | AES-256 (GCP-managed) | AES-256 (customer-managed) | 8.3.3.3 |
| **Sensitive Fields** | N/A | Field-level encryption (Cloud KMS) | 8.3.3.4 |

**PII Handling:**
- 🟢 MVP: No real customer data in logs; mock data only
- 🔵 Production: Data masking in UAT; DLP policies; GDPR right-to-erasure

**Audit Logging:**
```yaml
Logged events (7-year retention):
  - User authentication (logins, logouts, MFA)
  - Authorization (permission checks, denials)
  - Data access (documents, reports, portfolios)
  - Admin actions (user provisioning, role changes)
  - Security events (failed logins, suspicious activity)

Log format:
  - Timestamp (UTC)
  - User ID
  - Action performed
  - Resource accessed
  - Result (success/failure)
  - IP address, User agent, Session ID

Protection:
  - Immutable (append-only)
  - Encrypted at rest
  - Access restricted (compliance + IT security only)
```

## 8.4. Security Patterns

**PDF Reference:** Section 8.4

**Key Security Patterns:**

| Pattern | Implementation | PDF Ref |
|---------|----------------|---------|
| **API Authentication** | JWT tokens with signature verification | 8.4.1 |
| **CSRF Protection** | CSRF tokens for state-changing operations | 8.4.2 |
| **Rate Limiting** | Per-user, per-IP limits (login: 5 attempts/15min) | 8.4.3 |
| **Input Validation** | Zod schemas at API boundary + DB constraints | 8.4.4 |
| **Output Encoding** | XSS prevention via React auto-escaping | 8.4.5 |
| **Secure Sessions** | HttpOnly cookies, SameSite, secure flag | 8.4.6 |
| **Secrets Management** | GCP Secret Manager (no hardcoded secrets) | 8.4.7 |

**Security Testing:**
- 🟢 MVP: Code review, dependency scan, basic OWASP ZAP
- 🔵 Production: Full penetration testing, compliance audit, regular vulnerability assessments

---

# 9. REFERENCE ARCHITECTURE

**PDF Reference:** Section 9

**🔴 DECISION:** Include architecture diagrams or reference PDF?

**Recommendation:** See PDF Section 9 for detailed reference architecture diagrams including:
- Logical architecture diagrams
- Physical deployment diagrams
- Network topology
- Integration architecture
- Security architecture

---

# DETAILED TECHNICAL SPECIFICATIONS

**PDF Reference:** Detailed specifications sections

## Security Requirements

**PDF Reference:** Detailed Technical Specifications > Security Requirements

See Section 8 "Security Architecture" for comprehensive security specifications.

## API Integrations

**PDF Reference:** Detailed Technical Specifications > API Integrations

See Section 6.2 "External Interfaces" for comprehensive integration specifications.

## Cloud Infrastructure (GCP)

**PDF Reference:** Detailed Technical Specifications > Cloud Infrastructure

See Section 7 "Infrastructure (Physical) Architecture" for comprehensive GCP specifications.

## Data Architecture (Detailed)

**PDF Reference:** Detailed Technical Specifications > Data Architecture

See Section 6 "Data Architecture" for comprehensive data architecture specifications.

## Non-Functional Requirements (Detailed)

**PDF Reference:** Detailed Technical Specifications > Non-Functional Requirements

See Section 2.4 "Non-Functional Requirements" for detailed NFR specifications.

## System Architecture

**PDF Reference:** Detailed Technical Specifications > System Architecture

### System Architecture Diagram

See Section 5.1 "Logical Application Architecture" and PDF Section 9 for detailed diagrams.

### Data Flow Diagram

See Section 6.5 "Data Flow Diagram" and PDF Section 6.5 for detailed diagrams.

### RBAC Matrix

See Section 8.3.1 "Authentication & Authorization" for RBAC permission matrix.

---

# DECISION LOG

This section tracks all **[TO BE CONFIRMED]** items and conflicts requiring stakeholder decisions.

## Critical Decisions (Blocking MVP Development)

| ID | Decision Item | Options | Impact | Owner | Deadline | Status | Ref |
|----|--------------|---------|--------|-------|----------|--------|-----|
| **DEC-001** | **SSO Provider Selection** | A) Okta<br>B) ADFS | Auth architecture, integration timeline, license cost | Siu Kit FONG / HSBC IT Security | **End of Week 2** | 🔴 **OPEN** | 3.1, 6.2, 8.3 |
| **DEC-002** | **GCP Hosting Approval** | A) Approved<br>B) Use HSBC on-premise from start | Infrastructure platform, timeline, cost | Siu Kit FONG | **End of Week 2** | 🔴 **OPEN** | 7.1 |
| **DEC-003** | **Qlik Implementation Approach** | A) Mock dashboards (Chart.js)<br>B) Qlik Sense sandbox | Development effort, realism, license cost | Wilson TAI / Qlik vendor | **End of Month 1** | 🔴 **OPEN** | 5.2, 6.2 |

## High-Priority Decisions (Impact MVP Scope/Cost)

| ID | Decision Item | Options | Impact | Owner | Deadline | Status | Ref |
|----|--------------|---------|--------|-------|----------|--------|-----|
| **DEC-004** | **Monitoring Tool** | A) GCP Monitoring (free)<br>B) Datadog (~$500-1000/month production) | Monitoring capabilities, cost | Siu Kit FONG / Ops Team | End of Month 1 | 🔴 **OPEN** | 5.7, 7.3 |
| **DEC-005** | **Redis for MVP** | A) Skip Redis for MVP<br>B) Include from start | Session persistence, cost ($50-100/month) | Wilson TAI | End of Month 1 | 🔴 **OPEN** | 5.2, 6.3 |
| **DEC-006** | **PREPROD Environment** | A) Skip for MVP<br>B) Add for production<br>C) Add from start | Infrastructure cost ($2-3k/month), deployment complexity | Siu Kit FONG / Edgar Gehringer | End of Month 1 | 🔴 **OPEN** | 7.2 |
| **DEC-007** | **Multi-Region Deployment** | A) Single region (HK)<br>B) Multi-region (HK + Singapore) | DR/HA capability, 2x infrastructure cost | Siu Kit FONG / Edgar Gehringer | End of Month 1 | 🔴 **OPEN** | 7.5 |

## Medium-Priority Decisions (Impact Post-MVP)

| ID | Decision Item | Impact | Owner | Deadline | Status | Ref |
|----|--------------|--------|-------|----------|--------|-----|
| **DEC-008** | Production API Access Timeline | Confirms mock approach for MVP | Wilson TAI / Vendors | End of Month 1 | 🔴 **OPEN** | 6.2 |
| **DEC-009** | Compliance Audit Schedule | MVP launch timeline, remediation effort | HSBC Compliance / Siu Kit FONG | End of Month 1 | 🔴 **OPEN** | 8.3 |
| **DEC-010** | User Provisioning Process | MVP launch readiness | Marvis Lau / HSBC HR | End of Month 2 | 🔴 **OPEN** | 6.2 |

## Conflict Resolutions

| ID | Conflict | Source 1 (PDF) | Source 2 (Scope) | Resolution | Status | Ref |
|----|----------|---------------|------------------|------------|--------|-----|
| **CONF-001** | **User Capacity** | 200 concurrent | 20-30 pilot (MVP); 200 (production) | Clarify: 20-30 MVP, 200 production | ✅ **RESOLVED** | 2.4, 7.3 |
| **CONF-002** | **Dashboard Load Time** | < 2 seconds | < 3 seconds (MVP) | Use 3s MVP, 2s production | 🔴 **NEEDS APPROVAL** | 2.4 |
| **CONF-003** | **Data Migration** | Detailed migration | MVP uses mock data | Replace with "Mock Data Generation" | ✅ **RESOLVED** | 6.10 |
| **CONF-004** | **Architecture Complexity** | Production microservices + Kong | Simplified for mock integrations | Use simplified BFF (MVP); microservices (production) | 🔴 **NEEDS APPROVAL** | 5.1 |
| **CONF-005** | **Infrastructure Cost** | $5-8k/month | N/A | Clarify: $5-8k production; MVP ~$0.5-1k | ✅ **RESOLVED** | 7.3 |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-26 | Claude Code | Initial draft, aligned with PDF structure |
| 1.1 | 2025-10-26 | Claude Code | Restructured to match exact PDF table of contents |

**Cross-Reference Mapping:**
- This document Section 1 → PDF Section 1 (Service Overview)
- This document Section 2 → PDF Section 2 (Requirements)
- This document Section 3 → PDF Section 3 (Assumptions, Risks, Issues & Decisions)
- This document Section 4 → PDF Section 4 (Business Architecture)
- This document Section 5 → PDF Section 5 (Application Logical Architecture)
- This document Section 6 → PDF Section 6 (Data Architecture)
- This document Section 7 → PDF Section 7 (Infrastructure Physical Architecture)
- This document Section 8 → PDF Section 8 (Security Architecture)
- This document Section 9 → PDF Section 9 (Reference Architecture)
- This document Detailed Specs → PDF Detailed Technical Specifications

**Status:** 🔴 **DRAFT FOR REVIEW** - Requires stakeholder decisions (Decision Log section)

**Next Review:** After stakeholder feedback on critical decisions (DEC-001 to DEC-003)

---

**END OF DOCUMENT**
