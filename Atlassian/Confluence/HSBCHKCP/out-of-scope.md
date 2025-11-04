---
confluence_page_id: "4554829"
confluence_url: "https://tech-synthesis.atlassian.net/spaces/HSBCHKCP/pages/4554829"
title: "Out of Scope"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 2
type: "page"
parent_id: "4587822"
last_synced: "2025-10-26T00:00:00Z"
---

# Out of Scope

## Explicitly Excluded from MVP and Post-MVP Phases

### 1. Source System Modifications

**What's Excluded:**
- No development or modification of Appian, Clearwater, Seismic, Qlik Sense, MS Dynamics platforms
- Portal integrates with systems as-is via APIs
- No database schema changes in vendor systems
- No custom workflow development in vendor platforms

**Rationale:** Vendor system changes outside project control and budget

**Alternative Approach:** Use API integration, data transformation layers, and wrapper services

---

### 2. Native Mobile Applications

**What's Excluded:**
- No iOS native app development
- No Android native app development
- No mobile app store distribution

**In Scope:** Mobile access via responsive web design only

**Rationale:** MVP focuses on desktop workflows; native apps require significant additional investment (estimated 4-6 months additional development)

**Future Consideration:** Native mobile apps may be considered in future phases based on user demand

---

### 3. External Client Portal Access

**What's Excluded:**
- No self-service portal for external institutional clients
- Portal serves internal HSBC AM staff only
- No client login credentials or access provisioning

**Rationale:** External client access requires additional security, legal, compliance considerations beyond MVP scope

**Future Consideration:** External client access is a strategic future phase requiring:
- Additional security hardening
- Legal terms and conditions
- Client onboarding workflows
- Multi-level approval processes

---

### 4. Infrastructure Migration to HSBC Internal Systems

**What's Excluded:**
- MVP hosted on GCP only
- No migration to HSBC on-premise infrastructure during MVP
- No integration with HSBC internal data centers

**In Scope:** Detailed technical documentation will be provided for future migration

**Rationale:** HSBC infrastructure approval and migration timelines extend beyond MVP delivery window

**Future Path:** Post-MVP migration planned with full architecture transfer documentation

---

### 5. Real-Time Trading or Order Management

**What's Excluded:**
- No integration with trading systems
- No order execution platforms
- No real-time market data feeds
- No trade blotter functionality

**Rationale:** Trading workflows have separate systems; portal focuses on reporting and client service

**Clear Boundary:** Portal is for **reporting and analysis**, not trading operations

---

### 6. CRM Migration

**What's Excluded:**
- No migration of existing CRM data
- No replacement of MS Dynamics as system of record
- No CRM workflow automation
- No client relationship management features in MVP

**In Scope:** CRM integration for read-only access to client/billing data (Post-MVP)

**Rationale:** CRM integration for read-only access to client/billing data; full CRM functionality outside scope

---

### 7. Email/Communication Platform

**What's Excluded:**
- No replacement of Outlook/Teams for client communication
- No email server functionality
- No instant messaging features
- No video conferencing integration

**In Scope:** Portal provides notifications only (email alerts, in-app notifications)

**Rationale:** Enterprise communication tools managed by HSBC IT; portal complements but doesn't replace

---

### 8. Data Warehouse/Lake Development

**What's Excluded:**
- No creation of central data warehouse
- No data lake architecture
- No ETL platform development
- No master data management (MDM) system

**In Scope:** Portal consumes data from existing sources (Clearwater, Appian, etc.)

**Rationale:** Data architecture initiatives are separate strategic programs with different timelines and ownership

---

### 9. Advanced Analytics & ML

**What's Excluded (MVP):**
- No machine learning model development
- No predictive analytics engines
- No AI-powered recommendations
- No natural language processing (NLP)

**Exception:** Basic ML for document classification may be included if available via Seismic

**Future Consideration:** AI Assist prototype (Appendix F in BRD) is value-add exploration, not committed scope

---

### 10. Custom Reporting Engine Development

**What's Excluded:**
- No custom report builder from scratch
- No pixel-perfect report designer
- No custom charting library development

**In Scope:**
- Use existing vendor reporting tools (Clearwater, Qlik Sense)
- HSBC-branded templates using vendor capabilities

**Rationale:** Leverage vendor strengths rather than rebuild reporting functionality

---

### 11. Historical Data Migration

**What's Excluded:**
- No historical data migration from legacy systems (older than 2 years)
- No data cleansing of historical records
- No data reconciliation projects

**In Scope:** Access to current data from integrated systems going forward

**Rationale:** Historical data migration is separate data governance project

---

### 12. Multi-Language Support (MVP)

**What's Excluded (MVP):**
- No Traditional Chinese interface
- No Simplified Chinese interface
- No multi-language content management

**In Scope:** English-only for MVP

**Future Consideration:** Multi-language support for Post-MVP based on user requirements (decision needed by Month 1)

---

## Why These Items Are Out of Scope

### Budget Constraints

Items excluded to stay within MVP budget allocation

### Timeline Constraints

Items excluded to meet Q4 2025 MVP deadline

### Technical Constraints

Items requiring vendor system modifications or unavailable APIs

### Strategic Decisions

Items deferred to future phases based on business priorities

---

## Managing Scope Requests

### Process for Scope Addition Requests

1. **Submit Request:** Document proposed addition with business justification
2. **Impact Analysis:** Technical team assesses effort, timeline, budget impact
3. **Trade-off Analysis:** Identify what MVP features must be removed to accommodate
4. **Approval Required:** Edgar Gehringer (COO) approval for any MVP scope additions
5. **Post-MVP Backlog:** Most requests will be added to Post-MVP backlog

### Scope Change Control Board

**Members:**
- Edgar Gehringer (Final Authority)
- Jason Morrissey (Initiative Lead)
- Wilson TAI (Technical Assessment)
- Marvis Lau (Change Impact)

**Meeting Cadence:** Weekly during development phase

---

## Out of Scope Summary Table

| Category | Excluded Items | Rationale | Future |
|----------|----------------|-----------|--------|
| **Vendor Systems** | Appian, Clearwater, Seismic modifications | Outside control | N/A |
| **Mobile** | Native iOS/Android apps | Budget/timeline | Possible future |
| **External Access** | Client self-service portal | Security/compliance | Strategic future |
| **Infrastructure** | HSBC on-premise migration | Approval timelines | Post-MVP |
| **Trading** | Order execution, real-time trading | Separate systems | Out of scope permanently |
| **CRM** | MS Dynamics replacement | Separate system of record | Integration only |
| **Communication** | Email/Teams replacement | HSBC IT managed | Out of scope permanently |
| **Data Platform** | Data warehouse/lake | Separate strategic program | Separate initiative |
| **Advanced Analytics** | ML/AI engine development | Timeline/complexity | Exploration only |
| **Custom Reporting** | Report builder from scratch | Leverage vendor tools | Vendor-based approach |
| **Historical Data** | Legacy data migration | Separate project | Data governance team |
| **Multi-Language** | Chinese interface | MVP timeline | Post-MVP consideration |

---

**Related Pages:**
- Executive Summary
- Requirements
- Constraints and Assumptions
- Risks and Mitigation
