---
confluence_page_id: "4554757"
confluence_url: "https://tech-synthesis.atlassian.net/spaces/HSBCHKCP/pages/4554757"
title: "Executive Summary"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 2
type: "page"
parent_id: "4587822"
last_synced: "2025-10-26T00:00:00Z"
---

Executive Summary
=================

Problem
-------

HSBC Asset Management's client servicing and internal operations are severely hindered by a fragmented technology landscape.

### Current System Fragmentation

* Mandate onboarding workflows scattered across manual processes and disconnected tools
* Client reporting generated through inconsistent, manual methods
* Document management lacks centralized control and version tracking
* Performance data siloed in separate systems (Clearwater, FactSet)
* KPI dashboards built in isolation without unified data sources

### Key Pain Points

* **Operational Inefficiency** - Manual processes cause mandate onboarding cycles exceeding 30 days, with significant staff time wasted on data reconciliation
* **Data Access Delays** - Critical client information not available in real-time, impacting decision-making and client service quality
* **Inconsistent Reporting** - Ad-hoc report generation takes hours/days, with inconsistent formats and data quality across client deliverables
* **Increased Operational Risk** - Manual handoffs and lack of audit trails create compliance vulnerabilities and error-prone workflows
* **Financial Losses** - System inefficiencies have contributed to measurable financial losses through missed SLAs, client dissatisfaction, and operational overhead
* **Diminished Client Experience** - Slow response times, delayed reporting, and inability to provide self-service access damage client relationships

---

Proposed Solution
-----------------

Launch a secure, cloud-native **HSBC Client Portal** hosted on **Google Cloud Platform (GCP)**.

### MVP Deliverables

**Core Modules:**
- **Analytics Dashboard** (Qlik Sense) - Real-time performance and risk metrics
- **Sales Portal** (Tableau – test migration to Qlik Sense) - Pipeline tracking and sales analytics
- **Mandate Onboarding** (Appian – test SSO, simulate with PowerAutomate if Appian testing not available) - Workflow automation and status tracking
- **Document Inventory** (Seismic) - Centralized document management with version control
- **Client Reporting** (Clearwater test SSO and integration only) - Authentication and basic viewing capabilities

**Security & Access:**
- Implement persona-based access controls
- Integrate with HSBC SSO and multi-factor authentication (Post-MVP)

### Future Modules (Post-MVP)

* **Client Reporting** - Full module for Insurance + FactSet Digital Portal for WPB
* **Performance and Risk** (FactSet) - Advanced analytics and risk management
* **Fees & Billing** (Appian → PowerAutomate) - Automated invoice generation and payment tracking
* **Alternates Portal** (Current Alternates Portal) - Alternative investments management
* **Queries** (Microsoft Dynamics) - Client query and complaint management

---

Strategic Value
---------------

### If We Solve This

* ✅ Establish a **single source of truth** across all client interactions, enhancing transparency and data-driven decision-making
* ✅ Improve operational efficiency by reducing onboarding cycle time and automating reporting workflows
* ✅ Strengthen compliance and data security through robust access controls and audit trails
* ✅ Enhance client satisfaction with real-time insights, faster reporting, and a modern digital experience
* ✅ Position HSBC AM as a technology leader in client servicing
* ✅ Create scalable platform foundation for future digital capabilities

### If We Don't Solve This

* ❌ Continue bleeding clients to competitors with superior digital capabilities
* ❌ Maintain high operational costs from manual processes and system inefficiencies
* ❌ Face increasing compliance risk from fragmented systems and incomplete audit trails
* ❌ Miss business opportunities due to inability to make timely, data-driven decisions
* ❌ Experience continued financial losses from SLA breaches and operational errors
* ❌ Damage HSBC AM reputation through poor client experience and service quality

---

Expected Benefits
-----------------

| Benefit Category | Metric | Target |
| --- | --- | --- |
| **Operational Efficiency** | Mandate onboarding time reduction | 25% (from 40 days to ≤30 days) |
| **Operational Efficiency** | Manual reporting effort reduction | 50% |
| **Data Quality** | Data reconciliation issues | Eliminated (single source of truth) |
| **Compliance** | Audit trail completeness | 100% (comprehensive logging) |
| **Client Satisfaction** | NPS score | ≥50 for portal features |
| **System Availability** | Portal uptime SLA | 99.5% |
| **Data Refresh** | On-time data refresh | 99% by 6:00 AM HKT |
| **User Adoption** | Active users within 60 days | 80% of target users |

---

Timeline
--------

| Phase | Timeframe | Key Deliverables |
| --- | --- | --- |
| **Requirements & Design** | Months 1-2 | Stakeholder approval, architecture design, persona validation |
| **MVP Development** | Months 3-4 | Core modules development and integration |
| **Testing & UAT** | Q4 2025 | User acceptance testing with pilot group (50-75 users) |
| **MVP Launch** | Q4 2025 | Pilot deployment to Life and AM teams |
| **Post-MVP Enhancements** | H1 2026 | Fees & Billing, SSO/MFA, full Client Reporting |

---

Success Criteria
----------------

* [ ] All "Must Have" functional requirements implemented and tested
* [ ] User acceptance testing passed with ≥85% satisfaction score
* [ ] Performance targets achieved (200 concurrent users, <3 sec dashboard load)
* [ ] Security requirements satisfied with penetration testing passed
* [ ] KPI targets on track with baseline measurements established
* [ ] Stakeholder sign-off from Edgar Gehringer, Siu Kit FONG, Wilson TAI
* [ ] Production deployment checklist completed
* [ ] User training completed for all pilot user groups

---

**Related Pages:**
- Problem Statement
- Stakeholders
- Success Metrics
