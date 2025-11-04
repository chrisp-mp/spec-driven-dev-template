---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "11. Decision Log"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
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

**Related Pages:**
- [Technical Requirements Overview](./00-overview.md)
- [Assumptions, Risks & Decisions](./03-assumptions-risks-decisions.md)
- [Constraints and Assumptions](../constraints-and-assumptions.md)

---

**END OF DOCUMENT**
