---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "01. Service Overview"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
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

**Related Pages:**
- [Technical Requirements Overview](./00-overview.md)
- [Requirements](./02-requirements.md)
- [Business Requirements](../business-requirements/requirements.md)
