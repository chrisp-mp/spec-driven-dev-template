# HSBC Client Portal - MVP Scope Summary Report

**Document Version:** 2.0
**Date:** 2025-10-25
**Author:** Project Team
**Status:** For Stakeholder Review and Approval

---

## 🎯 CRITICAL CLARIFICATION: MVP = UI/UX PROTOTYPE WITH MOCK INTEGRATIONS

**THIS IS THE MOST IMPORTANT CHANGE IN MVP SCOPE DEFINITION**

The MVP is **NOT a production-integrated system**. It is a **UI/UX prototype** that validates the user experience using mock/simulated backend systems.

### What This Means:

| Aspect | MVP Approach | Post-MVP (Production) |
|--------|-------------|----------------------|
| **Integration Type** | Mock APIs and simulated data | Live production system integrations |
| **Data Source** | Sample/test data (5-10 mandates, 30-50 documents) | Real production data from Clearwater, Appian, Seismic, etc. |
| **Purpose** | Validate UI/UX with users before production investment | Full operational system for business use |
| **Exception** | **SSO/RBAC MUST be production-ready** (no mocks) | Full enterprise SSO with HSBC Active Directory |

### Why This Approach?

✅ **Reduces Risk:** Validates user experience before complex integrations
✅ **Accelerates Timeline:** No dependency on vendor API availability
✅ **Lowers Cost:** Minimal licensing and infrastructure for pilot
✅ **Enables Iteration:** Easy to modify based on user feedback
✅ **Production-Ready Architecture:** Seamless transition to live integrations

---

## Executive Summary

This report provides a comprehensive summary of the HSBC Asset Management Client Portal MVP scope, clarifying what is **IN** versus **OUT** of the Q4 2025 MVP delivery. This document has been created to ensure all stakeholders, vendors, and implementation teams have a shared understanding of MVP boundaries.

### Key Findings

1. **🚨 MVP IS A UI/UX PROTOTYPE** - All system integrations (except SSO/RBAC) use mock/simulated data
2. **SSO/RBAC Exception** - Authentication and authorization must be production-ready from day one
3. **Mock Integration Strategy** - Detailed mock data requirements ensure realistic user experience
4. **Seamless Transition** - Architecture designed for config-driven switch from mock to production
5. **Three Critical Scope Limitations** in MVP that are often misunderstood:
   - **Client Reporting** (REQ-F-005): MVP is **test SSO/integration ONLY**, not full automation
   - **Seismic Integration** (REQ-I-003): MVP is **READ-ONLY** sync, not bi-directional
   - **HSBC SSO** (REQ-I-006): MVP uses **production-pattern SSO** with temporary credentials
6. **Two Post-MVP Features** frequently confused as MVP:
   - **Fees & Billing** (REQ-F-007): Entirely Post-MVP Phase 1
   - **MS Dynamics Integration** (REQ-I-005): Entirely Post-MVP Phase 1

---

## Documentation Deliverables

The following documents now provide clear MVP scope definitions:

| Document | Purpose | Location | Status |
|----------|---------|----------|--------|
| **MVP Scope Definition** | Authoritative scope boundary document | `requirements/mvp-scope-definition.md` | ✅ Complete |
| **Requirements Traceability Matrix** | Full requirements mapping and test coverage | `requirements/requirements-traceability-matrix.md` | ✅ Complete |
| **Business Requirements (v1.3)** | Detailed requirements with MVP/Post-MVP markings | `requirements/business-requirements/client-portal-mvp.md` | ✅ Complete |
| **This Summary Report** | Executive summary for stakeholders | `requirements/mvp-scope-summary-report.md` | ✅ Complete |

---

## MVP Scope At-a-Glance

### ✅ INCLUDED in MVP (Q4 2025)

#### Functional Features
- ✅ **Role-Based Access Control** - Full implementation (REQ-F-001)
- ✅ **Document Upload & Classification** - Full implementation (REQ-F-002)
- ✅ **Mandate Onboarding Workflow Tracking** - Full dashboard with Appian integration (REQ-F-003)
- ✅ **KPI Dashboard** - Full embedded Qlik Sense analytics (REQ-F-004)
- ⚠️ **Client Reporting** - **TEST SSO/INTEGRATION ONLY** (REQ-F-005 - Limited Scope)
- ✅ **User Administration** - Full user lifecycle management (REQ-F-006)

#### System Integrations (ALL MOCK EXCEPT SSO/RBAC)
- 🔧 **Clearwater Analytics** - **MOCK REST API** with 5-10 sample mandates (REQ-I-001)
- 🔧 **Appian BPM** - **MOCK WORKFLOW UI** with 10-15 sample workflows (REQ-I-002)
- 🔧 **Seismic CMS** - **MOCK DOCUMENT REPOSITORY** with 30-50 sample documents (REQ-I-003)
- 🔧 **Qlik Sense** - **MOCK DASHBOARDS** or Qlik sandbox with sample data (REQ-I-004)
- ✅ **HSBC SSO/MFA** - **PRODUCTION-PATTERN SSO** (temporary credentials but production architecture) (REQ-I-006)
- 🔧 **HSBC HR System** - **MOCK USER PROVISIONING API** with 15-20 test users (REQ-I-007)

#### Platform & Infrastructure
- ✅ **Google Cloud Platform (GCP)** hosting
- ✅ **Web-based responsive design** (tablet-optimized)
- ✅ **99.5% portal uptime SLA**
- ✅ **8-hour RTO / 4-hour RPO** disaster recovery
- ✅ **GDPR, HKMA, MAS compliance** controls

### ❌ EXCLUDED from MVP (Post-MVP or Never)

#### Post-MVP Phase 1 (H1 2026)
- ❌ **Full Client Reporting Automation** - Report builder, HSBC templates, scheduled reports, FactSet integration
- ❌ **Fees & Billing Calculation** - Automated fee calculation and invoice generation
- ❌ **MS Dynamics CRM Integration** - Client queries, complaints, relationship management
- ❌ **MS Dynamics Finance Integration** - Invoice generation, payment tracking
- ❌ **Seismic Bi-Directional Sync** - Document upload and version control
- ❌ **Full HSBC SSO Integration** - SAML 2.0 / OAuth 2.0 enterprise SSO

#### Post-MVP Phase 2 (H2 2026+)
- ❌ **Notification & Alert System** - Email/in-app notifications, configurable alerts
- ❌ **Phone-Optimized Mobile Interface** - Native mobile apps or phone-responsive design
- ❌ **Multi-Language Support** - Traditional Chinese (English only in MVP)

#### Never in Scope (Any Phase)
- ❌ Native mobile applications (iOS/Android)
- ❌ External client portal access
- ❌ Real-time trading or order management
- ❌ CRM migration or replacement
- ❌ Email/communication platform replacement
- ❌ Data warehouse/lake development

---

## Critical Scope Clarifications

### 1. Client Reporting (REQ-F-005) - **MOST COMMONLY MISUNDERSTOOD**

**❌ INCORRECT ASSUMPTION:**
> "MVP includes full client reporting automation with HSBC-branded templates, ad-hoc reports, and scheduled report delivery"

**✅ CORRECT MVP SCOPE:**
> "MVP includes **Clearwater SSO test and basic integration only** - validating authentication, basic report viewing, and access controls"

**What's IN MVP:**
- Test Clearwater SSO integration
- Basic report viewing capabilities
- Authentication and authorization testing
- Access control validation

**What's in POST-MVP:**
- Report builder interface
- HSBC-branded templates
- Ad-hoc report generation (<5 min)
- Scheduled report automation
- Secure email delivery with expiring links
- FactSet Digital Portal integration for WPB
- Version history and audit trail

**Business Impact:** MVP users will NOT be able to generate custom client reports. This is a testing/integration phase only.

---

### 2. Seismic CMS Integration (REQ-I-003) - **FREQUENTLY MISUNDERSTOOD**

**❌ INCORRECT ASSUMPTION:**
> "MVP includes full document management with upload, version control, and bi-directional sync"

**✅ CORRECT MVP SCOPE:**
> "MVP includes **READ-ONLY sync** for document retrieval and metadata access only"

**What's IN MVP:**
- Read-only document retrieval from Seismic
- Metadata access (document type, client, date, owner)
- Document search and filtering
- Document preview and download
- Real-time query performance (<2 seconds)

**What's in POST-MVP:**
- Document upload through portal
- Version control and document history
- Bi-directional sync (portal ↔ Seismic)
- Document editing workflows
- Approval and publishing workflows

**Business Impact:** MVP users cannot upload documents via the portal. Documents must be uploaded to Seismic directly; portal provides view-only access.

---

### 3. HSBC SSO Integration (REQ-I-006) - **TEMPORARY WORKAROUND**

**❌ INCORRECT ASSUMPTION:**
> "MVP includes full enterprise SSO with HSBC Active Directory integration"

**✅ CORRECT MVP SCOPE:**
> "MVP uses **temporary credentials for pilot users** due to HSBC security approval timelines; full SSO is Post-MVP"

**What's IN MVP:**
- Temporary user credentials for pilot users
- Multi-factor authentication (MFA) for sensitive operations
- Session management and timeout controls
- Basic authentication logging

**What's in POST-MVP:**
- Full HSBC SSO integration (SAML 2.0 / OAuth 2.0)
- HSBC Active Directory authentication
- Single sign-on experience across HSBC systems
- Enterprise identity federation

**Business Impact:** MVP pilot users will have separate login credentials for the portal (not SSO). This is acceptable for the limited pilot but must be resolved for full rollout.

---

### 4. Fees & Billing (REQ-F-007) - **ENTIRELY POST-MVP**

**❌ INCORRECT ASSUMPTION:**
> "MVP includes fees and billing functionality since it's 'Critical' priority"

**✅ CORRECT MVP SCOPE:**
> "Fees & Billing is **Critical priority for Post-MVP Phase 1** - NOT included in MVP at all"

**What's NOT in MVP:**
- Management fee calculation
- Performance fee calculation
- Transaction fee tracking
- Automated invoice generation
- MS Dynamics Finance integration
- Approval workflows for billing

**What's in POST-MVP Phase 1:**
- All fee calculation formulas implemented
- Automated invoice generation
- Multi-stage approval workflow (Finance → CFO → Client)
- Integration with MS Dynamics Finance
- Payment tracking and reconciliation

**Business Impact:** MVP will NOT support any billing or fee calculation functionality. Existing manual processes continue during MVP pilot.

---

### 5. MS Dynamics Integration (REQ-I-005) - **ENTIRELY POST-MVP**

**❌ INCORRECT ASSUMPTION:**
> "MVP includes MS Dynamics for CRM and billing"

**✅ CORRECT MVP SCOPE:**
> "MS Dynamics integration (both CRM and Finance modules) is **entirely Post-MVP Phase 1**"

**What's NOT in MVP:**
- MS Dynamics CRM integration (client queries, complaints, relationships)
- MS Dynamics Finance integration (invoicing, payments, billing reconciliation)
- OAuth 2.0 authentication setup for Dynamics
- Real-time or batch sync with Dynamics

**What's in POST-MVP Phase 1:**
- MS Dynamics CRM for client relationship management
- MS Dynamics Finance for billing and invoicing
- REST API integration with OAuth 2.0
- Real-time invoice generation and payment tracking

**Business Impact:** MVP users will not have CRM or billing data from MS Dynamics within the portal. Existing Dynamics usage continues unchanged.

---

## Non-Functional Requirements - MVP Targets

### Performance Targets (FIRM COMMITMENTS)

| Metric | MVP Target | Measurement Method |
|--------|-----------|-------------------|
| **Dashboard Load Time** | ≤ 3 seconds (95% of requests) | Browser performance API |
| **Ad-hoc Report Generation** | < 5 minutes (90% of requests) | Application telemetry |
| **Standard Report Generation** | < 30 seconds (95% of requests) | Application telemetry |
| **Data Refresh SLA** | 99% on-time by 6:00 AM HKT | Automated monitoring |
| **Concurrent User Capacity** | 200 concurrent users | Load testing |
| **Report Processing Capacity** | 100 reports/minute | Load testing |
| **Document Search Performance** | < 2 seconds (95% of queries) | Application telemetry |

### Reliability Targets (FIRM COMMITMENTS)

| Metric | MVP Target | Notes |
|--------|-----------|-------|
| **Portal Uptime SLA** | **99.5%** for business-critical operations | Monthly measurement |
| **Business Hours Uptime** | 99.9% (6:00 AM - 8:00 PM HKT) | Higher SLA during work hours |
| **Maintenance Windows** | Sundays 12:00 AM - 6:00 AM HKT | Planned downtime only |
| **Recovery Time Objective (RTO)** | **8 hours** | System restoration time |
| **Recovery Point Objective (RPO)** | **4 hours** | Maximum data loss acceptable |
| **Backup Retention** | 30 days online; 7 years archived | Compliance requirement |

**⚠️ CRITICAL NOTE:** These are the **official MVP targets** from the requirements document. Any conflicting values in other documentation (e.g., Technology Documentation specifying RTO: 4h, RPO: 1h, Uptime: 99.9%) must be **RESOLVED immediately** to align with these approved targets.

---

## Success Metrics - MVP Milestones

| KPI | Current Baseline | MVP Target | Timeline | Owner |
|-----|------------------|-----------|----------|-------|
| **Mandate Onboarding Cycle Time** | 40+ days | ≤ 30 days (25% reduction) | Q1 2026 (3 months post-MVP) | Operations Manager |
| **Report Generation Time** | 2-3 hours (ad-hoc) | 90% in < 5 minutes | Q4 2025 (end of MVP pilot) | Technology Team |
| **Data Refresh SLA Compliance** | 85% on-time (by 8AM) | 99% on-time (by 6AM) | Q4 2025 (end of MVP pilot) | Wilson TAI |
| **User Adoption Rate** | N/A (new system) | 80% active within 2 months | Q1 2026 | Marvis Lau |
| **User Satisfaction (NPS)** | Baseline TBD | NPS ≥ 40 | Q1 2026 | Marvis Lau |
| **System Uptime** | Various legacy systems | 99.5% portal uptime | Monthly (ongoing) | Siu Kit FONG |

---

## Open Questions Requiring Immediate Resolution

### Critical Decisions (Week 1)

| # | Question | Impact | Owner | Due Date |
|---|----------|--------|-------|----------|
| 1 | **What is the exact MVP budget allocation?** | Resource planning, vendor contracts | Edgar Gehringer / Jason Morrissey | End of Week 1 |
| 3 | **Will HSBC IT approve GCP hosting for MVP?** | Platform selection, architecture | Siu Kit FONG | End of Week 2 |

### Important Decisions (Month 1)

| # | Question | Impact | Owner | Due Date |
|---|----------|--------|-------|----------|
| 2 | **Can Clearwater guarantee 99% on-time refresh by 6AM HKT?** | SLA targets, vendor SLA negotiations | Wilson TAI / Clearwater | End of Month 1 |
| 4 | **What are specific HSBC Life requirements differing from AM?** | Persona definition, feature requirements | Winky / Marvis Lau | End of Month 1 |
| 5 | **Multi-language support (English, Traditional Chinese) needed for MVP?** | UI development, testing scope | Marvis Lau | End of Month 1 |
| 6 | **Confirm RTO/RPO requirements - are 8h/4h acceptable?** | DR architecture, infrastructure costs | Siu Kit FONG / Edgar Gehringer | End of Month 1 |
| 7 | **FactSet integration in MVP or defer to Post-MVP?** | WPB requirements, integration scope | Joe (WPB) / Jason Morrissey | End of Month 1 |
| 8 | **Specific HKMA/MAS compliance requirements beyond GDPR?** | Compliance architecture, audit controls | Compliance team / Wilson TAI | End of Month 1 |

---

## Scope Change Control Process

To prevent scope creep and ensure MVP delivery by Q4 2025, the following change control process is **MANDATORY**:

### Change Request Procedure

1. **Submitter** completes written change request with:
   - Proposed change description
   - Business justification
   - Estimated impact on timeline, budget, resources
   - Proposed alternative solutions

2. **Initiative Lead** (Jason Morrissey) reviews for:
   - Alignment with MVP objectives
   - Impact assessment validation
   - Alternative options

3. **Business Owner** (Edgar Gehringer) approves or rejects based on:
   - Business value vs. cost/timeline impact
   - Risk to MVP delivery deadline
   - Strategic alignment

4. **Documentation** updated across all artifacts:
   - Requirements documents
   - Traceability matrix
   - Technology documentation
   - Test plans

5. **Communication** to all stakeholders:
   - Vendor teams
   - Implementation teams
   - Business stakeholders

### Scope Creep Risk

**Scope creep is identified as a HIGH PRIORITY RISK:**
- **Probability:** High
- **Impact:** High (timeline and budget overruns)
- **Mitigation:** Strict change control with Edgar Gehringer approval for ANY scope additions; out-of-scope items clearly documented; weekly scope review meetings

---

## Assumptions Requiring Validation

| ID | Assumption | Related Requirements | Validation Method | Owner | Due Date | Status |
|----|-----------|---------------------|-------------------|-------|----------|--------|
| **ASM-001** | Clearwater API supports minimum 500 requests/hour | REQ-I-001, REQ-P-003 | Vendor API documentation review + load testing | Wilson TAI | End of Month 1 | ⏳ Open |
| **ASM-002** | User personas finalized prior to MVP deployment | REQ-F-001, REQ-U-001 | User interviews (25-30 participants) | Marvis Lau | End of Month 1 | 🔄 In Progress |
| **ASM-003** | Appian workflows available by Month 2 | REQ-I-002, REQ-F-003 | Vendor confirmation + technical readiness check | Wilson TAI | End of Month 2 | ⏳ Open |
| **ASM-004** | Seismic API supports 2-second response time | REQ-I-003, REQ-P-005 | API performance testing | Wilson TAI | End of Month 1 | ⏳ Open |
| **ASM-005** | GCP approved by HSBC IT Security by Q3 2025 | ALL (platform dependency) | Security review submission + approval tracking | Siu Kit FONG | Q3 2025 | ⏳ Open |
| **ASM-006** | MS Dynamics integration deferred to Post-MVP | REQ-I-005, REQ-F-007 | Stakeholder confirmation | Jason Morrissey | N/A | ✅ Confirmed |
| **ASM-007** | Qlik Sense licenses available | REQ-I-004, REQ-F-004 | License procurement + technical feasibility | Wilson TAI | End of Month 1 | ⏳ Open |

---

## Risks to MVP Delivery

| Risk | Probability | Impact | Mitigation | Owner |
|------|------------|--------|------------|-------|
| **Vendor integration delays** (Appian, Seismic, Clearwater) | Medium | High | Use placeholder UI for MVP; prioritize critical integrations (Clearwater, Appian); weekly vendor calls | Jason Morrissey |
| **GCP hosting not approved** - platform change mid-project | Low | Very High | Complete security review in Month 1; document migration path to HSBC infrastructure | Siu Kit FONG |
| **SSO/MFA integration delays** create security gaps | Medium | Medium | Use temporary credentials for MVP pilot; escalate with HSBC IT; implement MFA as interim | Siu Kit FONG |
| **Scope creep during MVP** causes timeline overruns | High | High | **Enforce strict change control**; weekly scope reviews | Jason Morrissey |
| **Clearwater cannot meet 99% SLA** target | Medium | Medium | Negotiate SLA; adjust target if needed; establish fallback procedures | Wilson TAI |

---

## Next Steps & Action Items

### Immediate Actions (Week 1)

| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| Confirm MVP budget allocation | Edgar Gehringer | End of Week 1 | ⏳ Pending |
| Review and approve MVP Scope Definition document | Edgar Gehringer, Jason Morrissey, Wilson TAI | End of Week 1 | ⏳ Pending |
| Distribute scope documents to all stakeholders | Jason Morrissey | End of Week 1 | ⏳ Pending |
| Schedule GCP security review with HSBC IT | Siu Kit FONG | End of Week 2 | ⏳ Pending |

### Month 1 Actions

| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| Obtain Clearwater API specifications and SLA commitments | Wilson TAI | End of Month 1 | ⏳ Pending |
| Complete user persona validation interviews | Marvis Lau | End of Month 1 | 🔄 In Progress |
| Confirm Appian webhook readiness timeline | Wilson TAI | End of Month 1 | ⏳ Pending |
| Validate Seismic API performance | Wilson TAI | End of Month 1 | ⏳ Pending |
| Confirm Qlik Sense license availability | Wilson TAI | End of Month 1 | ⏳ Pending |
| Resolve RTO/RPO target discrepancies | Siu Kit FONG / Edgar Gehringer | End of Month 1 | ⚠️ **CRITICAL** |
| Determine multi-language requirement for MVP | Marvis Lau | End of Month 1 | ⏳ Pending |
| Clarify HKMA/MAS compliance requirements | Compliance team / Wilson TAI | End of Month 1 | ⏳ Pending |

### Ongoing

| Action | Owner | Frequency | Status |
|--------|-------|-----------|--------|
| Weekly scope review meetings | Jason Morrissey | Weekly | 🔄 Ongoing |
| Vendor coordination calls | Wilson TAI | Weekly | 🔄 Ongoing |
| Change control board meetings | Edgar Gehringer | As needed | 🔄 Ongoing |
| Risk register review | Jason Morrissey | Bi-weekly | 🔄 Ongoing |

---

## Stakeholder Sign-Off

This MVP Scope Summary Report requires review and approval from:

| Role | Name | Approval Status | Date | Comments |
|------|------|----------------|------|----------|
| **Business Owner / Sponsor** | Edgar Gehringer | ⏳ Pending | - | - |
| **Initiative Lead** | Jason Morrissey | ⏳ Pending | - | - |
| **Programme Manager** | Marvis H Y Lau | ⏳ Pending | - | - |
| **Technical Lead** | Wilson C W TAI | ⏳ Pending | - | - |
| **IT Head** | Siu Kit FONG | ⏳ Pending | - | - |

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.0 | 2025-10-25 | Claude Code | **MAJOR UPDATE:** Added critical clarification that MVP uses mock integrations (not production systems); Updated all integration descriptions to reflect mock approach; Exception: SSO/RBAC must be production-ready |
| 1.0 | 2025-10-25 | Claude Code | Initial MVP Scope Summary Report created from mvp-scope-definition.md v1.0 and requirements-traceability-matrix.md v1.0 |

---

## Related Documents

1. **MVP Scope Definition** - `requirements/mvp-scope-definition.md` (Authoritative scope document)
2. **Requirements Traceability Matrix** - `requirements/requirements-traceability-matrix.md` (Full requirements mapping)
3. **Business Requirements** - `requirements/business-requirements/client-portal-mvp.md` v1.3 (Detailed requirements)
4. **User Personas** - `requirements/business-requirements/user-personas-*.md` (User research)
5. **Technology Architecture Documentation** - To be aligned with this scope definition

---

**END OF REPORT**
