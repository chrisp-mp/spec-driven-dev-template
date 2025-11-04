---
confluence_page_id: "4685856"
confluence_url: "https://tech-synthesis.atlassian.net/spaces/HSBCHKCP/pages/4685856"
title: "Success Metrics"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 2
type: "page"
parent_id: "4587822"
last_synced: "2025-10-26T00:00:00Z"
---

# Success Metrics

## Key Performance Indicators (KPIs)

### KPI 1: Mandate Onboarding Cycle Time

**Current State:** 40+ days average end-to-end

**Target:** ≤ 30 days (25% reduction)

**Timeline:** Achieve by end of Q1 2026 (3 months post-MVP)

**Measurement Method:** Automated tracking in Appian from initial request to account activation

**Success Thresholds:**
- 🟢 Green: ≤30 days (Target achieved)
- 🟡 Yellow: 31-35 days (On track but needs attention)
- 🔴 Red: >35 days (Risk - requires intervention)

---

### KPI 2: Report Generation Time

**Current State:** 2-3 hours for ad-hoc reports, 30 minutes for standard reports

**Target:** 90% of users generate ad-hoc reports in under 5 minutes

**Timeline:** Achieve by end of MVP pilot (Q4 2025)

**Measurement Method:** System telemetry tracking report request to delivery time

**Success Thresholds:**
- 🟢 Green: ≥90% under 5 minutes
- 🟡 Yellow: 80-89% under 5 minutes
- 🔴 Red: <80% under 5 minutes

---

### KPI 3: Data Refresh SLA Compliance

**Current State:** 85% on-time (by 8:00 AM HKT)

**Target:** 99% on-time (by 6:00 AM HKT)

**Timeline:** Achieve by end of MVP pilot (Q4 2025)

**Measurement Method:** Automated monitoring of Clearwater ETL completion timestamps

**Success Thresholds:**
- 🟢 Green: ≥99% on-time
- 🟡 Yellow: 95-98% on-time
- 🔴 Red: <95% on-time

---

### KPI 4: User Adoption Rate

**Current State:** N/A (new system)

**Target:** 80% of target users actively using portal within 60 days of launch

**Timeline:** Achieve by Q1 2026

**Measurement Method:** Active users per week / Total provisioned users

**Calculation:**

`Adoption Rate = (Active Users in Past 7 Days) / (Total Provisioned Users) × 100%`

**Success Thresholds:**
- 🟢 Green: ≥80% adoption
- 🟡 Yellow: 65-79% adoption
- 🔴 Red: <65% adoption

---

### KPI 5: Client Satisfaction (NPS)

**Current State:** Baseline to be established

**Target:** NPS ≥ 50 for client-facing portal features

**Timeline:** Measure quarterly starting Q1 2026

**Measurement Method:** Quarterly NPS survey of institutional clients

**NPS Calculation:**

`NPS = % Promoters (9-10) - % Detractors (0-6)`

**Success Thresholds:**
- 🟢 Green: NPS ≥50 (Excellent)
- 🟡 Yellow: NPS 30-49 (Good)
- 🔴 Red: NPS <30 (Needs improvement)

---

### KPI 6: Operational Cost Reduction

**Current State:** Baseline FTE effort for reporting and onboarding

**Target:** 30% reduction in manual effort hours

**Timeline:** Achieve by H2 2026 (post full deployment)

**Measurement Method:** Time tracking for key processes before/after portal implementation

**Measurement Areas:**
- Manual report generation hours
- Mandate onboarding coordination time
- Data reconciliation effort
- Document management overhead

---

### KPI 7: Portal Uptime SLA

**Current State:** N/A (new system)

**Target:** 99.5% uptime for business-critical operations

**Timeline:** Maintain from MVP launch (Q4 2025)

**Measurement Method:** Automated system monitoring and alerting

**Calculation:**

`Uptime % = (Total Time - Downtime) / Total Time × 100%`

**Allowable Downtime:**
- 99.5% = ~3.6 hours/month
- 99.9% target during business hours = ~43 minutes/month (6AM-8PM HKT)

---

## Success Criteria Checklist

### MVP Launch Criteria (Q4 2025)

* [ ] All "Must Have" functional requirements implemented and tested
* [ ] All acceptance criteria met with documented test results
* [ ] User acceptance testing passed with ≥ 85% satisfaction score
* [ ] Performance targets achieved in load testing (200 concurrent users, < 3 sec dashboard load)
* [ ] Security requirements satisfied with penetration testing passed
* [ ] KPI targets on track with baseline measurements established
* [ ] Stakeholder sign-off from Edgar Gehringer (COO), Siu Kit FONG (IT), Wilson TAI (Architecture)
* [ ] Production deployment checklist completed including disaster recovery validation
* [ ] User training completed for all pilot user groups
* [ ] Documentation complete (user guides, admin guides, technical architecture)

### Post-MVP Success Criteria (H1 2026)

* [ ] Fees & Billing module deployed with 100% fee calculation accuracy
* [ ] SSO/MFA integration completed and tested
* [ ] Full Client Reporting automation operational
* [ ] Seismic bi-directional sync implemented
* [ ] MS Dynamics CRM and Finance integrations live
* [ ] 80% user adoption achieved across all user groups
* [ ] NPS ≥50 achieved for client-facing features
* [ ] 30% operational cost reduction validated

---

## KPI Dashboard Summary

| KPI | Current | Target | Status | Timeline |
|-----|---------|--------|--------|----------|
| **Onboarding Cycle Time** | 40+ days | ≤30 days | 🟡 Baseline | Q1 2026 |
| **Report Generation** | 2-3 hours | <5 min (90%) | 🟡 Baseline | Q4 2025 |
| **Data Refresh SLA** | 85% @ 8AM | 99% @ 6AM | 🟡 Baseline | Q4 2025 |
| **User Adoption** | N/A | 80% in 60 days | 🟡 Pre-launch | Q1 2026 |
| **Client NPS** | TBD | ≥50 | 🟡 Pre-launch | Q1 2026 |
| **Cost Reduction** | Baseline | 30% reduction | 🟡 Baseline | H2 2026 |
| **Portal Uptime** | N/A | 99.5% | 🟡 Pre-launch | Q4 2025 |

---

## Measurement Cadence

### Daily Monitoring

* Portal uptime and availability
* Data refresh completion status
* System performance metrics (dashboard load times, report generation)

### Weekly Reporting

* User adoption trends
* Report generation volume and performance
* Mandate onboarding progress
* Incident and issue tracking

### Monthly Review

* KPI dashboard review with steering committee
* Trend analysis and forecasting
* Risk and issue escalation
* Resource and budget tracking

### Quarterly Business Review

* Executive KPI summary
* NPS survey results
* Cost reduction validation
* Strategic alignment assessment
* Post-MVP roadmap updates

---

**Related Pages:**
- Executive Summary
- Requirements
- Stakeholders
- Risks and Mitigation
