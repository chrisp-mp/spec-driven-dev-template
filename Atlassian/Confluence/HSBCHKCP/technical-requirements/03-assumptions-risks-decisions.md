---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "03. Assumptions, Risks, Issues & Decisions"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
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

See Section "[Decision Log](./11-decision-log.md)" for comprehensive decision tracking.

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

**Related Pages:**
- [Technical Requirements Overview](./00-overview.md)
- [Requirements](./02-requirements.md)
- [Business Architecture](./04-business-architecture.md)
- [Decision Log](./11-decision-log.md)
- [Constraints and Assumptions](../constraints-and-assumptions.md)
