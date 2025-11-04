---
confluence_page_id: "4587882"
confluence_url: "https://tech-synthesis.atlassian.net/spaces/HSBCHKCP/pages/4587882"
title: "Risks and Mitigation"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 2
type: "page"
parent_id: "4587822"
last_synced: "2025-10-26T00:00:00Z"
---

# Risks and Mitigation

## Risk Register

### RISK-001: Vendor Integration Delays

**Risk:** Delays in vendor integration (Appian, Seismic, Clearwater) cause missed MVP timeline

**Probability:** Medium

**Impact:** High

**Risk Score:** HIGH

**Consequences:**
- Missed Q4 2025 MVP delivery target
- Reduced functionality in initial release
- Stakeholder confidence erosion

**Mitigation Strategy:**
- Use placeholder UI with manual updates for MVP
- Prioritize critical integrations (Clearwater, Appian) over nice-to-have (full Seismic sync)
- Establish weekly vendor coordination calls
- Build integration testing into sprint cycles
- Maintain parallel manual processes as fallback

**Owner:** Jason Morrissey

**Status:** Open - Mitigation in progress

---

### RISK-002: Incomplete Persona Validation

**Risk:** Incomplete or delayed persona validation leads to misaligned access controls and poor UX

**Probability:** High

**Impact:** High

**Risk Score:** CRITICAL

**Consequences:**
- Rework of permissions model (2-4 week delay)
- Poor user experience damaging adoption
- Security gaps from incorrect access controls

**Mitigation Strategy:**
- Socialize early persona drafts with business units in Month 1
- Build flexible role mapping allowing post-launch adjustments
- Conduct user workshops every 2 weeks
- Get early sign-off from business unit leaders
- Design permission system for easy reconfiguration

**Owner:** Marvis Lau

**Status:** Open - Early engagement planned

---

### RISK-003: Clearwater Data Refresh Failures

**Risk:** Data refresh failures from Clearwater impact KPI dashboard accuracy and client reporting

**Probability:** Medium

**Impact:** High

**Risk Score:** HIGH

**Consequences:**
- Inaccurate KPI dashboards mislead decision-making
- Client reports contain stale data
- SLA breaches for data refresh commitments

**Mitigation Strategy:**
- Implement nightly ETL fallback using alternate data source
- Alert system for data latency with escalation to operations
- Maintain 24-hour cache for graceful degradation
- Build data staleness indicators into UI
- Negotiate SLA guarantees with Clearwater vendor

**Owner:** Wilson TAI

**Status:** Open - Architecture design in progress

---

### RISK-004: SSO/MFA Integration Delays

**Risk:** SSO/MFA integration delays create security gaps or force manual login workarounds

**Probability:** Medium

**Impact:** Medium

**Risk Score:** MEDIUM

**Consequences:**
- Security gaps during MVP pilot
- Poor user experience with manual logins
- Compliance concerns from temporary credentials

**Mitigation Strategy:**
- Use temporary login credentials for MVP pilot users
- Escalate with HSBC IT (Siu Kit FONG) for priority support
- Implement MFA as interim solution if SSO unavailable
- Design authentication abstraction layer for easy SSO swap
- Document security compensating controls for pilot

**Owner:** Siu Kit FONG

**Status:** Open - Post-MVP planned

---

### RISK-005: Scope Creep

**Risk:** Scope creep during MVP phase causes timeline and budget overruns

**Probability:** High

**Impact:** High

**Risk Score:** CRITICAL

**Consequences:**
- Q4 2025 MVP deadline missed
- Budget overruns
- Team burnout and quality issues

**Mitigation Strategy:**
- Enforce strict change control with Edgar Gehringer approval for any scope additions
- Document out-of-scope items clearly in BRD
- Hold weekly scope review meetings
- Use backlog for post-MVP feature requests
- Communicate "MVP first, enhance later" mindset

**Owner:** Jason Morrissey

**Status:** Open - Change control process defined

---

### RISK-006: Limited Stakeholder Engagement

**Risk:** Limited stakeholder engagement leads to misalignment on requirements and delayed approvals

**Probability:** Medium

**Impact:** Medium

**Risk Score:** MEDIUM

**Consequences:**
- Missed decision points delaying development
- Misaligned features discovered late
- Rework required after stakeholder review

**Mitigation Strategy:**
- Schedule regular check-ins (weekly) with key stakeholders
- Use visual demos and prototypes to drive engagement
- Escalate blockers to Edgar Gehringer quickly
- Provide executive summaries for busy stakeholders
- Establish decision-making delegation

**Owner:** Marvis Lau

**Status:** Open - Communication plan established

---

### RISK-007: Regulatory Changes During Build

**Risk:** Regulatory changes during build require rework and compliance delays

**Probability:** Low

**Impact:** Medium

**Risk Score:** LOW

**Consequences:**
- Rework of data handling and security features
- Compliance validation delays
- Potential launch postponement

**Mitigation Strategy:**
- Monitor HKMA, MAS, GDPR regulatory updates monthly
- Design portal with flexible reporting and audit capabilities
- Maintain compliance buffer in timeline
- Engage legal/compliance teams in design reviews
- Build configurable compliance controls

**Owner:** Wilson TAI

**Status:** Open - Monitoring process defined

---

### RISK-008: Clearwater Data Quality Issues

**Risk:** Clearwater data quality issues require manual intervention, negating automation benefits

**Probability:** Medium

**Impact:** High

**Risk Score:** HIGH

**Consequences:**
- Manual data cleansing negates automation value
- User satisfaction targets missed
- Delayed reporting turnaround times

**Mitigation Strategy:**
- Conduct data quality audit in Month 1
- Implement data validation rules in ETL pipeline
- Establish data governance process with Clearwater vendor
- Build data quality dashboards for monitoring
- Define data quality SLAs with Clearwater

**Owner:** Wilson TAI

**Status:** Open - Data audit scheduled

---

### RISK-009: Poor User Adoption

**Risk:** User adoption fails due to poor training or change resistance

**Probability:** Medium

**Impact:** High

**Risk Score:** HIGH

**Consequences:**
- Low usage rates (< 60% target)
- Continued use of legacy manual processes
- ROI targets not achieved

**Mitigation Strategy:**
- Develop comprehensive training program with role-specific content
- Identify power users as champions
- Provide ongoing support through helpdesk and office hours
- Gather early user feedback and iterate
- Communicate business benefits clearly

**Owner:** Marvis Lau

**Status:** Open - Training plan in development

---

### RISK-010: GCP Infrastructure Security Issues

**Risk:** GCP infrastructure fails to meet HSBC security requirements, forcing platform change mid-project

**Probability:** Low

**Impact:** Very High

**Risk Score:** HIGH

**Consequences:**
- 4-8 week delay for infrastructure migration
- Budget overruns for rearchitecture
- Potential project cancellation

**Mitigation Strategy:**
- Complete HSBC IT security review and approval in Month 1 before development starts
- Document migration path to HSBC infrastructure for post-MVP
- Maintain vendor-agnostic architecture
- Get written security approval before committing
- Have contingency plan for alternative hosting

**Owner:** Siu Kit FONG

**Status:** Open - Security review scheduled Month 1

---

### RISK-011: Data Privacy Compliance Violations

**Risk:** Data privacy compliance (GDPR, local HK regulations) violations lead to regulatory penalties

**Probability:** Medium

**Impact:** High

**Risk Score:** HIGH

**Consequences:**
- Regulatory fines and penalties
- Reputational damage
- Project shutdown until compliance achieved

**Mitigation Strategy:**
- Engage legal and compliance teams early in design phase
- Implement data residency controls
- Conduct privacy impact assessments
- Ensure audit trail retention compliance (7 years minimum)
- Regular compliance audits during development

**Owner:** Wilson TAI / Compliance Team

**Status:** Open - Compliance engagement planned

---

## Risk Summary Dashboard

| Risk ID | Risk Description | Probability | Impact | Score | Owner | Status |
|---------|------------------|-------------|--------|-------|-------|--------|
| RISK-001 | Vendor Integration Delays | Medium | High | HIGH | Jason Morrissey | Open |
| RISK-002 | Incomplete Persona Validation | High | High | CRITICAL | Marvis Lau | Open |
| RISK-003 | Clearwater Data Refresh Failures | Medium | High | HIGH | Wilson TAI | Open |
| RISK-004 | SSO/MFA Integration Delays | Medium | Medium | MEDIUM | Siu Kit FONG | Open |
| RISK-005 | Scope Creep | High | High | CRITICAL | Jason Morrissey | Open |
| RISK-006 | Limited Stakeholder Engagement | Medium | Medium | MEDIUM | Marvis Lau | Open |
| RISK-007 | Regulatory Changes | Low | Medium | LOW | Wilson TAI | Open |
| RISK-008 | Data Quality Issues | Medium | High | HIGH | Wilson TAI | Open |
| RISK-009 | Poor User Adoption | Medium | High | HIGH | Marvis Lau | Open |
| RISK-010 | GCP Infrastructure Security | Low | Very High | HIGH | Siu Kit FONG | Open |
| RISK-011 | Data Privacy Compliance | Medium | High | HIGH | Wilson TAI | Open |

---

## Risk Heat Map

### Critical Risks (Immediate Attention Required)

* ⚠️ **RISK-002:** Incomplete Persona Validation
* ⚠️ **RISK-005:** Scope Creep

### High Risks (Active Monitoring Required)

* 🔶 **RISK-001:** Vendor Integration Delays
* 🔶 **RISK-003:** Clearwater Data Refresh Failures
* 🔶 **RISK-008:** Data Quality Issues
* 🔶 **RISK-009:** Poor User Adoption
* 🔶 **RISK-010:** GCP Infrastructure Security
* 🔶 **RISK-011:** Data Privacy Compliance

### Medium Risks (Standard Monitoring)

* 🟡 **RISK-004:** SSO/MFA Integration Delays
* 🟡 **RISK-006:** Limited Stakeholder Engagement

### Low Risks (Watch List)

* 🟢 **RISK-007:** Regulatory Changes

---

## Risk Review Cadence

**Weekly Risk Reviews:** Project team reviews risk register and mitigation progress

**Monthly Steering Committee:** Executive risk escalation and decision-making

**Ad-hoc:** Critical risk triggers immediate escalation

---

**Related Pages:**
- Constraints and Assumptions
- Success Metrics
- Stakeholders
- Requirements
