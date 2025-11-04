---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "Technical Requirements - Overview"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
---

# Technical Requirements - Overview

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

## Table of Contents

**Note:** This document follows the exact structure of "HSBC Client Portal Technology documentation MVP (final).pdf" for easy cross-reference.

### Technical Requirements Sections

- **[01. Service Overview](./01-service-overview.md)** - Service details, design history, and implementation phases
- **[02. Requirements](./02-requirements.md)** - Users, user stories, functional/non-functional requirements
- **[03. Assumptions, Risks & Decisions](./03-assumptions-risks-decisions.md)** - Assumptions, constraints, dependencies, design decisions
- **[04. Business Architecture](./04-business-architecture.md)** - Core business capabilities and key integrations
- **[05. Application Architecture](./05-application-architecture.md)** - Logical architecture, technology stack, sequence flows
- **[06. Data Architecture](./06-data-architecture.md)** - Data scope, external interfaces, database design, data flows
- **[07. Infrastructure Architecture](./07-infrastructure-architecture.md)** - Technology selection, environments, infrastructure design
- **[08. Security Architecture](./08-security-architecture.md)** - Security approach, threat model, security solution design
- **[09. Reference Architecture](./09-reference-architecture.md)** - Architecture diagrams and visual references
- **[10. Detailed Specifications](./10-detailed-specifications.md)** - Detailed technical specifications
- **[11. Decision Log](./11-decision-log.md)** - Critical decisions and conflict resolutions

---

## Document Purpose

This technical requirements documentation provides comprehensive technical specifications for the HSBC Asset Management Client Portal, covering:

1. **MVP Implementation (Q4 2025):** UI/UX prototype with mock integrations for 20-30 pilot users
2. **Production Implementation (Q1-Q2 2026):** Live production system with full integrations for 200+ users

The documentation is structured to align with the "HSBC Client Portal Technology documentation MVP (final).pdf" while clearly distinguishing between MVP and production requirements using scope badges.

---

## How to Use This Documentation

1. **Scope Badges:** Pay attention to 🟢 MVP, 🔵 POST-MVP, 🟡 BOTH, and 🔴 DECISION NEEDED badges
2. **Critical Sections:** Review the MVP Mock Integration Approach above before proceeding
3. **Cross-References:** Follow links to related business requirements documents
4. **Decision Log:** Track all open decisions requiring stakeholder approval in Section 11

---

**Related Pages:**
- [Requirements Overview](../business-requirements/requirements.md)
- [Constraints and Assumptions](../constraints-and-assumptions.md)
- [Success Metrics](../success-metrics.md)
