---
# Jira/Confluence Metadata
confluence:
  space: HSBCPM
  parent: Project Management
  labels: [timeline, project-plan, mvp]

jira:
  project: HSBC
  issue_type: Epic
  components: [Project Management]
  labels: [timeline, planning]

# Document Metadata
title: "HSBC Client Portal - Project Timeline"
status: approved
version: 2.0
author: Project Management Team
created: 2025-09-22
last_updated: 2025-10-08
reviewers: [Project Manager, Technical Lead, Product Manager]
related_docs:
  - specifications/architecture/system-overview
  - requirements/functional-requirements/authentication-authorization
---

# HSBC Client Portal - Project Timeline

**Project Manager:** Lucky Bunao  
**Project Start:** September 22, 2025  
**Project End:** January 30, 2026  
**Duration:** 19 weeks  
**Company:** HSBC

---

## Executive Summary

This document defines the complete project timeline for the HSBC Client Portal MVP development. The project is divided into 8 major phases spanning 19 weeks, with clear milestones, dependencies, and deliverables.

**Key Milestones:**
- Infrastructure Ready: Oct 5, 2025
- Authentication Complete: Oct 19, 2025
- Integrations Ready: Nov 9, 2025
- MVP Feature Complete: Jan 1, 2026
- Production Go-Live: Jan 30, 2026

---

## Phase Overview

| Phase | Name | Duration | Start | End | Team | Status |
|-------|------|----------|-------|-----|------|--------|
| 0 | Infrastructure & Architecture | 2 weeks | Sep 22 | Oct 5 | DevOps + Dev | Not Started |
| 1 | SSO Authentication & RBAC | 2 weeks | Oct 6 | Oct 19 | 2 Devs | Not Started |
| 2 | System Integrations | 3 weeks | Oct 20 | Nov 9 | 2 Devs | Not Started |
| 3 | Mandate Onboarding Dashboard | 2.5 weeks | Nov 10 | Nov 27 | 2 Devs | Not Started |
| 4 | KPI Management Dashboard | 3 weeks | Nov 28 | Dec 18 | 2 Devs | Not Started |
| 5 | Client Reporting Module | 2 weeks | Dec 19 | Jan 1 | 2 Devs | Not Started |
| 6 | Integration Testing | 2 weeks | Jan 2 | Jan 15 | All | Not Started |
| 7 | UAT & Production Deployment | 2 weeks | Jan 16 | Jan 30 | All | Not Started |

---

## Detailed Phase Breakdown

### Phase 0: Infrastructure & Architecture Foundation

**Duration:** 2 weeks (Sep 22 - Oct 5)  
**Deliverable:** D0.1 - Infrastructure Ready  
**Owner:** DevOps Lead  
**Dependencies:** None

**Objectives:**
- GCP environment fully configured
- Database and cache layers operational
- CI/CD pipeline functional
- Monitoring and logging enabled

**Tasks:**

#### Week 1: GCP Environment Setup
- [ ] Create GCP project and enable required APIs (1 day)
- [ ] Configure VPC, subnets, firewall rules (2 days)
- [ ] Set up Secret Manager for credentials (1 day)
- [ ] Configure Cloud IAM roles and service accounts (2 days)

#### Week 1-2: Database & Storage
- [ ] Provision CloudSQL PostgreSQL instance (1 day)
- [ ] Configure Redis (Memorystore) for caching (1 day)
- [ ] Set up Cloud Storage buckets (1 day)
- [ ] Create initial database schemas (2 days)

#### Week 2: API Gateway & CI/CD
- [ ] Deploy Kong API Gateway (1 day)
- [ ] Configure API Gateway routes (1 day)
- [ ] Set up Cloud Build for backend (2 days)
- [ ] Set up Cloud Build for frontend (2 days)
- [ ] Configure staging/production environments (2 days)

**Success Criteria:**
- [ ] All services accessible in staging
- [ ] CI/CD pipeline deploys successfully
- [ ] Monitoring dashboards operational

---

### Phase 1: SSO Authentication & RBAC

**Duration:** 2 weeks (Oct 6 - Oct 19)  
**Deliverable:** D1.1 - Authentication System  
**Owner:** Dev Team Lead  
**Dependencies:** Phase 0  
**Estimated Hours:** 160 hours

**Related Specifications:**
- [SSO Authentication & RBAC Spec](../specifications/features/sso-authentication-rbac.md)
- [Authentication Requirements](../requirements/functional-requirements/authentication-authorization.md)

**Objectives:**
- OpenAM SSO integration complete
- JWT token management functional
- RBAC system operational
- Frontend auth components ready

**Tasks:**

#### Week 1: Backend Authentication
- [ ] Implement OpenAM SSO redirect flow (2 days) - Dev 1
- [ ] Build SSO callback handler (2 days) - Dev 1
- [ ] Build JWT generation service (3 days) - Dev 1
- [ ] Implement token validation middleware (2 days) - Dev 1
- [ ] Design role permissions matrix (1 day) - Dev 2
- [ ] Implement permission evaluation logic (3 days) - Dev 2
- [ ] Build Redis-based session storage (2 days) - Dev 2

#### Week 2: RBAC & Frontend
- [ ] Implement refresh token logic (2 days) - Dev 1
- [ ] Build Entra ID API client (2 days) - Dev 1
- [ ] Implement role sync service (2 days) - Dev 1
- [ ] Build client-level access control (2 days) - Dev 2
- [ ] Create AuthContext and AuthProvider (2 days) - Dev 2
- [ ] Build LoginPage component (2 days) - Dev 2
- [ ] Create ProtectedRoute wrapper (2 days) - Dev 2

#### Testing & Documentation
- [ ] Write unit tests for auth services (2 days)
- [ ] Write integration tests (2 days)
- [ ] Security review and pen testing (1 day)

**Success Criteria:**
- [ ] SSO login flow works end-to-end
- [ ] Users can access features based on role
- [ ] Session management functional
- [ ] 90%+ test coverage on auth code

---

### Phase 2: System Integrations Foundation

**Duration:** 3 weeks (Oct 20 - Nov 9)  
**Deliverable:** D1.5 - Core Integrations  
**Owner:** Integration Lead  
**Dependencies:** Phase 0, Phase 1  
**Estimated Hours:** 168 hours

**Related Specifications:**
- [System Integrations Requirements](../requirements/functional-requirements/system-integrations.md)

**Objectives:**
- Appian BPM integration (webhooks + API)
- Clearwater ETL pipeline operational
- Qlik Sense SSO configured
- IBM BPM integration ready
- MS Dynamics CRM sync functional

**Tasks:**

#### Week 1: Appian & Clearwater (Priority 1)
- [ ] Build Appian REST API client (3 days) - Dev 1
- [ ] Create Appian webhook receiver (2 days) - Dev 1
- [ ] Implement polling fallback (2 days) - Dev 1
- [ ] Build Clearwater API client (3 days) - Dev 2
- [ ] Design performance data models (2 days) - Dev 2
- [ ] Create Dataflow ETL pipeline (5 days) - Dev 2

#### Week 2: Qlik & IBM BPM
- [ ] Configure Qlik SSO (2 days) - Dev 1
- [ ] Build SSO token generation (2 days) - Dev 1
- [ ] Implement iframe embedding (2 days) - Dev 1
- [ ] Build IBM BPM API client (2 days) - Dev 2
- [ ] Schedule daily ETL (6 AM HKT) (2 days) - DevOps
- [ ] Test ETL pipeline (2 days) - Dev 2

#### Week 3: MS Dynamics & Testing
- [ ] Build Dataverse API client (2 days) - Dev 1
- [ ] Implement daily CRM sync (1 day) - Dev 1
- [ ] Build on-demand CRM queries (1 day) - Dev 1
- [ ] Test all integrations end-to-end (1 day) - Both
- [ ] Document integration APIs (1 day) - Dev 1

**Success Criteria:**
- [ ] All 5 integrations tested successfully
- [ ] Clearwater ETL runs daily at 6 AM
- [ ] Appian webhooks received in real-time
- [ ] Qlik dashboards embed properly

---

### Phase 3: Mandate Onboarding Dashboard

**Duration:** 2.5 weeks (Nov 10 - Nov 27)  
**Deliverable:** D1.2 - Onboarding Dashboard  
**Owner:** Feature Team Lead  
**Dependencies:** Phase 2 (Appian)  
**Estimated Hours:** 152 hours

**Related Specifications:**
- [Mandate Onboarding Dashboard Spec](../specifications/features/mandate-onboarding-dashboard.md)

**Tasks:**
- See artifact above for detailed task breakdown

**Success Criteria:**
- [ ] Dashboard displays all active onboardings
- [ ] Real-time updates via WebSocket < 1 sec
- [ ] Filtering and sorting functional
- [ ] Mobile responsive

---

### Phase 4: KPI Management Dashboard

**Duration:** 3 weeks (Nov 28 - Dec 18)  
**Deliverable:** D1.3 - KPI Dashboard  
**Owner:** Feature Team Lead  
**Dependencies:** Phase 2 (Clearwater, Qlik)  
**Estimated Hours:** 160 hours

**Related Specifications:**
- [KPI Management Dashboard Spec](../specifications/features/kpi-management-dashboard.md)

**Tasks:**
- See artifact above for detailed task breakdown

**Success Criteria:**
- [ ] Performance metrics displayed for all mandates
- [ ] Period selection works (MTD, QTD, YTD, etc.)
- [ ] Qlik dashboards embedded
- [ ] Export to PDF/Excel functional

---

### Phase 5: Client Reporting Module

**Duration:** 2 weeks (Dec 19 - Jan 1)  
**Deliverable:** D1.4 - Reporting Module  
**Owner:** Feature Team Lead  
**Dependencies:** Phase 4  
**Estimated Hours:** 128 hours

**Related Specifications:**
- [Client Reporting Spec](../specifications/features/client-reporting.md)

**Tasks:**
- See artifact above for detailed task breakdown

**Success Criteria:**
- [ ] Report generation works for all formats
- [ ] Scheduled reports deliver via email
- [ ] Report templates customizable

---

### Phase 6: Integration Testing & Performance

**Duration:** 2 weeks (Jan 2 - Jan 15)  
**Deliverable:** D2.0 - Production-Ready System  
**Owner:** QA Lead  
**Dependencies:** Phase 5  
**Estimated Hours:** 120 hours

**Objectives:**
- End-to-end testing complete
- Performance validated at scale
- Security testing passed
- Critical bugs fixed

**Tasks:**

#### Week 1: Testing
- [ ] End-to-end workflow testing (2 days)
- [ ] Load testing: 200 concurrent users (2 days)
- [ ] API performance testing (2 days)
- [ ] Database optimization (2 days)
- [ ] Penetration testing (2 days)
- [ ] Vulnerability scanning (2 days)

#### Week 2: Bug Fixes
- [ ] Fix critical bugs (3 days)
- [ ] Fix high-priority bugs (2 days)
- [ ] Regression testing (2 days)

**Success Criteria:**
- [ ] Load tests pass at 200 concurrent users
- [ ] No critical security vulnerabilities
- [ ] API response times < target SLAs
- [ ] Zero P0/P1 bugs remaining

---

### Phase 7: UAT & Production Deployment

**Duration:** 2 weeks (Jan 16 - Jan 30)  
**Deliverable:** D3.0 - Production Launch  
**Owner:** Project Manager  
**Dependencies:** Phase 6  
**Estimated Hours:** 136 hours

**Objectives:**
- User acceptance testing complete
- Production environment ready
- Documentation complete
- Training delivered
- Production go-live successful

**Tasks:**

#### Week 1: UAT & Setup
- [ ] UAT with Operations team (2 days)
- [ ] UAT with Portfolio Directors (3 days)
- [ ] UAT with Compliance team (2 days)
- [ ] Provision production resources (2 days)
- [ ] Configure production database (1 day)
- [ ] Complete API documentation (2 days)
- [ ] Write user guides (2 days)

#### Week 2: Training & Deployment
- [ ] Train Operations team (2 days)
- [ ] Train Portfolio Directors (2 days)
- [ ] Deploy backend services (2 days)
- [ ] Deploy frontend application (1 day)
- [ ] Run smoke tests in production (2 days)
- [ ] Production go-live (1 day)
- [ ] Monitor and stabilize (2 days)

**Success Criteria:**
- [ ] UAT sign-off from all stakeholders
- [ ] All users trained
- [ ] Production deployment successful
- [ ] No critical issues in first 48 hours

---

## Resource Allocation

### Team Structure

**Development Team:**
- Dev 1 (Full-stack): 504 hours
- Dev 2 (Full-stack): 432 hours
- DevOps Engineer: 168 hours

**Supporting Roles:**
- Project Manager: 20% allocation
- Security Officer: Testing phases
- Product Manager: UAT and training

### Weekly Effort Distribution

| Phase | Dev 1 (hrs/wk) | Dev 2 (hrs/wk) | DevOps (hrs/wk) |
|-------|----------------|----------------|-----------------|
| Phase 0 | 8 | 0 | 32 |
| Phase 1 | 44 | 36 | 0 |
| Phase 2 | 27 | 24 | 5 |
| Phase 3 | 29 | 32 | 0 |
| Phase 4 | 29 | 21 | 3 |
| Phase 5 | 36 | 28 | 0 |
| Phase 6 | 24 | 24 | 12 |
| Phase 7 | 20 | 20 | 28 |

---

## Dependencies & Critical Path

### Critical Path

```
Phase 0 → Phase 1 → Phase 2 → Phase 3 → Phase 6 → Phase 7
```

**Total Duration:** 19 weeks  
**Buffer:** Minimal (must stay on schedule)

### Key Dependencies

1. **Phase 1 blocks all features**
   - Authentication must be complete before feature development
   - Risk: OpenAM integration delays

2. **Phase 2 Clearwater blocks Phase 4**
   - ETL pipeline must be operational for KPI dashboard
   - Risk: Data transformation complexity

3. **Phase 2 Appian blocks Phase 3**
   - Webhook integration must work for onboarding dashboard
   - Risk: Webhook reliability issues

4. **All features must complete before Phase 6**
   - Cannot start integration testing until features done
   - Risk: Feature scope creep

---

## Risk Register

| ID | Risk | Probability | Impact | Mitigation | Owner |
|----|------|-------------|--------|------------|-------|
| R1 | OpenAM integration delays | Medium | High | Early integration testing in Phase 1 | Dev 1 |
| R2 | Clearwater ETL complexity | High | High | Start ETL development early in Phase 2 | Dev 2 |
| R3 | Appian webhook unreliability | Medium | Medium | Implement polling fallback | Dev 1 |
| R4 | Performance issues at scale | Medium | Medium | Load testing in Phase 6 | DevOps |
| R5 | Security vulnerabilities | Low | High | Security testing in Phase 6 | Security |
| R6 | UAT reveals major issues | Medium | High | Include 20% buffer time | PM |
| R7 | Resource availability | Medium | Medium | Cross-training between devs | PM |
| R8 | Scope creep | High | High | Strict change control process | PM |

---

## Change Control Process

**For timeline changes:**
1. Submit change request to Project Manager
2. Impact analysis (schedule, resources, dependencies)
3. Approval from stakeholders if > 2 days impact
4. Update timeline and communicate to team
5. Update this document and sync to Jira/Confluence

**Change Approval Authority:**
- < 2 days: Project Manager
- 2-5 days: Technical Lead + PM
- > 5 days: Steering Committee

---

## Communication Plan

**Weekly Status Updates:**
- Every Monday 9 AM HKT
- Format: Email + Dashboard update
- Recipients: Stakeholders, team

**Daily Standups:**
- Every day 10 AM HKT (15 min)
- Format: What done, what next, blockers
- Attendees: Dev team

**Phase Review Meetings:**
- End of each phase
- Format: Demo + retrospective
- Attendees: Full team + stakeholders

---

## References

- [Project Requirements](../requirements.md)
- [Feature Specifications](../specifications/features/)
- [Architecture Overview](../specifications/architecture/system-overview.md)
- [Jira Epic: HSBC-001](https://jira.hsbc.com/browse/HSBC-001)

---

## Appendix: Gantt Chart

_[TODO: Generate Gantt chart visualization]_

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-09-22 | PM Team | Initial timeline |
| 2.0 | 2025-10-08 | Claude | Revised based on spec analysis |
