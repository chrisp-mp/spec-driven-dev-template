---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "04. Business Architecture"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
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

**Full Integration Specifications:** See Section [Data Architecture](./06-data-architecture.md) for detailed integration architecture.

---

**Related Pages:**
- [Technical Requirements Overview](./00-overview.md)
- [Requirements](./02-requirements.md)
- [Application Architecture](./05-application-architecture.md)
- [Data Architecture](./06-data-architecture.md)
