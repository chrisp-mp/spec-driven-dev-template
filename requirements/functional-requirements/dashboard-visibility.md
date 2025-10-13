---
# Jira/Confluence Metadata
confluence:
  space: HSBCREQ
  parent: Functional Requirements
  labels: [requirement, functional, dashboard, visibility]

jira:
  project: HSBC
  issue_type: Story
  components: [Requirements, Dashboard]
  labels: [requirement, dashboard, kpi]
  custom_fields:
    deliverable: "D1.2"
    work_package: "WP2"

# Document Metadata
title: "Requirement: Unified Dashboard and Visibility"
status: approved
version: 2.0
author: Product Team
created: 2025-09-12
last_updated: 2025-10-07
reviewers: [Product Manager, Operations Manager, Investment Team Lead]
related_docs:
  - specifications/features/mandate-onboarding-dashboard
  - specifications/features/kpi-management-dashboard
  - requirements/business-requirements/unified-client-portal
---

# Requirement: Unified Dashboard and Visibility

## Executive Summary

The HSBC Client Portal requires centralized dashboards providing real-time visibility into mandate onboarding workflows, portfolio performance KPIs, and operational metrics. These dashboards must consolidate information from multiple backend systems (Appian, Clearwater, Qlik) into intuitive, actionable views that enable proactive decision-making and client service.

**Priority:** High
**Status:** Approved
**Target Delivery:** Q4 2025 (MVP)

---

## Problem Statement

### Current Situation

HSBC Asset Management teams currently lack centralized visibility into critical operational and performance data:

**Fragmented Information:**
- Mandate onboarding status scattered across Appian, email, and spreadsheets
- Performance data in Clearwater, Qlik, and various Excel files
- Operational metrics not consolidated anywhere
- No single view of client health or portfolio status

**Operational Challenges:**
- **Delayed Problem Detection:** Issues identified too late to mitigate
- **Manual Status Tracking:** Hours spent compiling status updates
- **Reactive vs. Proactive:** Cannot anticipate issues before they become critical
- **Client Service Impact:** Cannot quickly answer client inquiries
- **Management Blind Spots:** Leadership lacks visibility into operations

**Key Pain Points:**
- Portfolio Managers spend 2-3 hours daily gathering data from multiple systems
- Operations Managers have no visibility into onboarding bottlenecks
- Client Servicing cannot quickly check mandate status during client calls
- Management meetings require extensive pre-work to compile status reports
- Overdue tasks and at-risk mandates not flagged until too late

### Desired Outcome

Unified dashboard system that provides:

**Real-Time Visibility:**
- Current status of all mandate onboardings
- Latest performance metrics for all portfolios
- Operational metrics and alerts
- Single source of truth for all stakeholders

**Proactive Alerts:**
- Overdue tasks automatically flagged
- Performance anomalies highlighted
- At-risk mandates identified
- Threshold breaches notified

**Role-Based Views:**
- Executives see high-level summaries
- Portfolio Managers see detailed performance
- Operations sees workflow status
- Compliance sees audit-related metrics

**Mobile Access:**
- Full dashboard access on tablets
- Key metrics on smartphones
- Real-time updates regardless of location

**Expected Benefits:**
- **Time Savings:** 10-15 hours per week per user (no manual data gathering)
- **Faster Issue Resolution:** Identify problems 3-5 days earlier
- **Better Client Service:** Answer inquiries in < 1 minute (vs. hours)
- **Informed Decisions:** Real-time data enables proactive management
- **Reduced Risk:** Early warning of compliance or performance issues

### Business Impact

**If we solve this:**
- Reduce operational issues by 40% through early detection
- Improve client satisfaction by 30% (faster responses)
- Save 10-15 hours per user per week
- Reduce mandate onboarding cycle time by 20%
- Enable data-driven decision making

**If we don't solve this:**
- Continue wasting 30% of staff time on manual data gathering
- Miss early warning signs of issues
- Poor client service due to information delays
- Management decisions based on stale or incomplete data
- Competitive disadvantage as industry moves to real-time visibility

---

## Stakeholders

### Primary Stakeholders

| Stakeholder | Role | Interest | Influence |
|-------------|------|----------|-----------|
| Operations Manager | Daily User | Workflow visibility and efficiency | High |
| Portfolio Directors | Daily User | Performance visibility and alerts | High |
| Client Servicing | Daily User | Status visibility for client inquiries | High |
| Executive Management | Consumer | High-level summaries and trends | Medium |
| Compliance Team | Reviewer | Audit-related metrics | Medium |

### End Users

**User Group 1: Portfolio Directors / Investment Team**
- **Size:** 25 users
- **Frequency of Use:** Daily, 4-6 hours per day
- **Technical Proficiency:** Medium
- **Key Needs:** Performance dashboards, alerts for threshold breaches

**User Group 2: Operations Managers**
- **Size:** 10 users
- **Frequency of Use:** Daily, full day
- **Technical Proficiency:** Medium-High
- **Key Needs:** Workflow visibility, bottleneck identification, task management

**User Group 3: Client Servicing / Relationship Managers**
- **Size:** 15 users
- **Frequency of Use:** Daily, 4-5 hours per day
- **Technical Proficiency:** Medium
- **Key Needs:** Client status, quick lookups, mandate details

**User Group 4: Executive Management**
- **Size:** 5 users
- **Frequency of Use:** Daily, 30 minutes for review
- **Technical Proficiency:** Low-Medium
- **Key Needs:** High-level summaries, trends, exception reports

---

## User Personas

### Persona 1: David Wong - Operations Manager

**Background:**
- **Demographics:** 38 years old, 10 years with HSBC
- **Experience:** Manages mandate onboarding team of 12
- **Goals:** Ensure smooth onboarding, identify bottlenecks, meet SLAs

**Needs:**
- Dashboard showing all active onboardings
- Visual indicators for overdue tasks
- Drill-down into specific mandate details
- Alerts for at-risk mandates
- Exportable status reports for management

**Pain Points:**
- Spends 2 hours daily gathering status from Appian and emails
- Bottlenecks identified too late to resolve proactively
- Difficult to prioritize team work without visibility
- Management asks for status updates requiring manual compilation

**Quote:** "I need to see at a glance which mandates are on track and which need attention. Right now, I'm flying blind until something breaks."

### Persona 2: Sarah Chen - Senior Portfolio Director

**Background:**
- **Demographics:** 42 years old, 15 years with HSBC
- **Experience:** Manages $2B across 8 client mandates
- **Goals:** Maximize portfolio performance, proactive risk management

**Needs:**
- Dashboard with performance overview for all portfolios
- Alerts when returns fall below benchmarks
- Historical trend charts
- Quick comparison across mandates
- Mobile access for client meetings

**Pain Points:**
- Must log into multiple systems to get complete performance picture
- Cannot quickly check performance during client calls
- No alerts for performance issues until monthly review
- Difficult to spot trends across portfolios

**Quote:** "I need a cockpit view of all my portfolios. When a client calls, I should be able to pull up their performance in seconds, not minutes."

### Persona 3: Emily Wong - Client Relationship Manager

**Background:**
- **Demographics:** 31 years old, 5 years with HSBC
- **Experience:** Manages 20 institutional client relationships
- **Goals:** Excellent client service, quick response to inquiries

**Needs:**
- Client-centric dashboard view
- Mandate onboarding status for client inquiries
- Latest performance metrics
- Recent activity and updates
- Mobile access for client visits

**Pain Points:**
- Cannot answer client questions without checking multiple systems
- Must schedule callbacks to gather information
- No visibility into onboarding progress for clients
- Clients frustrated by delayed responses

**Quote:** "When a client calls asking about their mandate status, I should be able to tell them immediately, not 'let me check and call you back.'"

---

## Use Cases

### Use Case 1: Morning Dashboard Review

**Actor:** Operations Manager (David)
**Goal:** Review overnight updates and prioritize day's work
**Frequency:** Daily (each morning)

**Preconditions:**
- User authenticated
- Dashboard data refreshed overnight

**Main Flow:**
1. User logs into portal
2. Lands on Operations Dashboard (default for role)
3. Dashboard displays summary cards:
   - Active mandates: 45
   - Overdue tasks: 3 (red alert)
   - At-risk mandates: 5 (yellow warning)
   - Completed this week: 12
4. User reviews overdue tasks list
5. User clicks overdue mandate to see details
6. User assigns team members to urgent tasks
7. User sets up alerts for at-risk mandates
8. User exports summary for team meeting

**Alternative Flows:**
- **Alt 1 (No Issues):** All green, user proceeds with planned work
- **Alt 2 (Critical Alert):** System alert shown on login, user addresses immediately

**Exception Flows:**
- **Error 1 (Stale Data):** Dashboard shows last refresh time with warning

**Postconditions:**
- User has prioritized work for the day
- Team members assigned to urgent tasks
- Alerts configured

### Use Case 2: Client Call - Quick Performance Lookup

**Actor:** Client Relationship Manager (Emily)
**Goal:** Answer client performance question during call
**Frequency:** 5-10 times per day

**Preconditions:**
- User authenticated
- Client on phone asking about Q3 performance

**Main Flow:**
1. User on call with client
2. Client asks: "How did we perform in Q3?"
3. User searches for client in dashboard search bar
4. User selects client from results
5. Dashboard displays client overview with key metrics
6. User sees Q3 performance: +9.2% vs. +7.5% benchmark
7. User communicates performance to client
8. Client satisfied, call continues

**Alternative Flows:**
- **Alt 1 (Multiple Mandates):** User selects specific mandate from client view
- **Alt 2 (Detailed Questions):** User drills into attribution details

**Exception Flows:**
- **Error 1 (Data Not Available):** User sees "Data pending, available after 9 AM"
- **Error 2 (Client Not Found):** User sees "No access" - contacts operations

**Postconditions:**
- Client question answered in < 30 seconds
- Positive client experience
- Access logged for audit

### Use Case 3: Portfolio Director Daily Performance Review

**Actor:** Portfolio Director (Sarah)
**Goal:** Review performance across all portfolios, identify concerns
**Frequency:** Daily (morning and afternoon)

**Preconditions:**
- User authenticated
- Performance data refreshed (T+1)

**Main Flow:**
1. User navigates to KPI Dashboard
2. Dashboard loads summary view:
   - 8 portfolios displayed as cards
   - Green/yellow/red status indicators
   - Sparkline charts showing trends
3. User notices one portfolio with yellow indicator (underperforming)
4. User clicks portfolio card
5. Detailed view shows:
   - YTD return: +5.2% vs. benchmark +7.5%
   - Underperformance: -2.3%
   - Attribution shows negative sector allocation
6. User decides to rebalance, navigates to trading system
7. User sets alert for continued underperformance

**Alternative Flows:**
- **Alt 1 (Mobile Access):** User checks dashboard on tablet during commute
- **Alt 2 (Comparison View):** User selects multiple portfolios for side-by-side comparison

**Exception Flows:**
- **Error 1 (Delayed Data):** Dashboard shows "Data as of [date]" with warning
- **Error 2 (Missing Attribution):** Shows note "Attribution pending from Clearwater"

**Postconditions:**
- User aware of portfolio status
- Action taken on underperforming portfolio
- Alert configured for ongoing monitoring

---

## Functional Requirements

### Core Functionality

**REQ-F-001: Mandate Onboarding Dashboard**
- **Priority:** Must Have
- **Rationale:** Critical operational visibility
- **Acceptance Criteria:**
  - [ ] Display all active mandate onboardings
  - [ ] Show workflow stage and completion %
  - [ ] Highlight overdue tasks with red indicator
  - [ ] Real-time updates from Appian (< 5 min lag)
  - [ ] Filter by client, status, assigned user
  - [ ] Drill-down to task-level detail

**REQ-F-002: KPI Performance Dashboard**
- **Priority:** Must Have
- **Rationale:** Investment performance visibility
- **Acceptance Criteria:**
  - [ ] Display performance metrics for all accessible mandates
  - [ ] Show returns vs. benchmarks
  - [ ] Time period selector (MTD, QTD, YTD, custom)
  - [ ] Visual charts and sparklines
  - [ ] Color-coded status indicators
  - [ ] Export to PDF/Excel

**REQ-F-003: Real-Time Alerts and Notifications**
- **Priority:** Must Have
- **Rationale:** Proactive issue identification
- **Acceptance Criteria:**
  - [ ] Configurable threshold alerts (performance, overdue, etc.)
  - [ ] Visual indicators on dashboard
  - [ ] In-app notification center
  - [ ] Optional email/SMS notifications
  - [ ] Alert history and acknowledgment tracking

**REQ-F-004: Role-Based Dashboard Views**
- **Priority:** Must Have
- **Rationale:** Different users need different views
- **Acceptance Criteria:**
  - [ ] Default dashboard based on user role
  - [ ] Customizable dashboard layouts (within role permissions)
  - [ ] Save dashboard preferences
  - [ ] Quick-switch between available dashboards

**REQ-F-005: Mobile-Responsive Design**
- **Priority:** Must Have
- **Rationale:** Users need access on-the-go
- **Acceptance Criteria:**
  - [ ] Full functionality on tablets (iPad, Android)
  - [ ] Key metrics visible on smartphones
  - [ ] Touch-optimized navigation
  - [ ] Charts render correctly on mobile
  - [ ] Responsive layout adapts to screen size

**REQ-F-006: Search and Quick Access**
- **Priority:** Must Have
- **Rationale:** Fast information retrieval
- **Acceptance Criteria:**
  - [ ] Global search for clients, mandates
  - [ ] Recent items list
  - [ ] Favorites/bookmarks
  - [ ] Search results in < 2 seconds
  - [ ] Search across all accessible data

**REQ-F-007: Data Refresh and Staleness Indicators**
- **Priority:** Must Have
- **Rationale:** Users need to know data currency
- **Acceptance Criteria:**
  - [ ] Last refresh timestamp displayed
  - [ ] Visual indicator if data > 24 hours old
  - [ ] Manual refresh button
  - [ ] Auto-refresh every 15 minutes (configurable)
  - [ ] Refresh in progress indicator

**REQ-F-008: Export and Sharing**
- **Priority:** Should Have
- **Rationale:** Share insights with stakeholders
- **Acceptance Criteria:**
  - [ ] Export dashboard views to PDF
  - [ ] Export data to Excel
  - [ ] Schedule automated exports
  - [ ] Share via email with secure link
  - [ ] Maintain formatting in exports

### Data Requirements

**REQ-D-001: Mandate Onboarding Data**
- **Description:** Workflow status and task details
- **Source:** AMG Appian workflows
- **Format:** JSON via REST API + webhooks
- **Quality:** Real-time via webhook, 15-min polling fallback

**REQ-D-002: Performance Data**
- **Description:** Portfolio returns, risk metrics, attribution
- **Source:** Clearwater Analytics
- **Format:** Daily ETL to portal database
- **Quality:** T+1 freshness (available by 9 AM HKT daily)

**REQ-D-003: KPI Definitions**
- **Description:** Metric definitions, thresholds, benchmarks
- **Source:** Portal configuration
- **Format:** Database records
- **Quality:** Validated on configuration, versioned changes

### Integration Requirements

**REQ-I-001: Appian Workflow Integration**
- **System:** AMG Appian
- **Purpose:** Onboarding workflow status
- **Method:** REST API + webhooks
- **Frequency:** Real-time webhook + 15-min polling

**REQ-I-002: Clearwater Performance Integration**
- **System:** Clearwater Analytics
- **Purpose:** Portfolio performance data
- **Method:** Daily ETL + on-demand API
- **Frequency:** Daily batch at 6 AM + real-time queries

**REQ-I-003: Qlik Sense Embedding**
- **System:** Qlik Sense
- **Purpose:** Advanced analytics dashboards
- **Method:** SSO + iframe embedding
- **Frequency:** Real-time user access

---

## Non-Functional Requirements

### Performance

**REQ-P-001: Dashboard Load Time**
- Initial dashboard load: < 3 seconds (p95)
- Rationale: User experience and productivity

**REQ-P-002: Data Refresh Performance**
- Dashboard refresh: < 1 second (p95)
- Rationale: Real-time feel, minimize wait time

**REQ-P-003: Search Performance**
- Search results: < 2 seconds (p95)
- Rationale: Quick information access

**REQ-P-004: Concurrent Users**
- Support 200 simultaneous dashboard users
- Rationale: Peak usage during morning review

### Usability

**REQ-U-001: Intuitive Navigation**
- Maximum 2 clicks to any dashboard
- Clear visual hierarchy
- Rationale: Minimize learning curve

**REQ-U-002: Visual Clarity**
- Color-coded status indicators (red/yellow/green)
- Clear metric labels
- Consistent layout across dashboards
- Rationale: Quick comprehension, reduce errors

**REQ-U-003: Customization**
- Users can rearrange dashboard widgets
- Save layout preferences
- Reset to defaults
- Rationale: Personalization improves efficiency

### Reliability

**REQ-R-001: Dashboard Availability**
- 99.9% uptime SLA
- Graceful degradation if data source unavailable
- Rationale: Critical visibility tool

**REQ-R-002: Data Consistency**
- Dashboard shows consistent data across views
- Timestamp indicates data currency
- Rationale: Prevent confusion and errors

---

## Success Metrics

### Key Performance Indicators (KPIs)

**KPI 1: Dashboard Adoption**
- **Current:** 0% (new system)
- **Target:** 90% of users accessing daily within 3 months
- **Timeline:** 3 months post-launch
- **Measurement Method:** Daily active users from analytics

**KPI 2: Time to Information**
- **Current:** 5-10 minutes average (manual lookup)
- **Target:** < 30 seconds average
- **Timeline:** From go-live
- **Measurement Method:** User survey + time tracking

**KPI 3: Early Issue Detection**
- **Current:** Issues detected 3-5 days late on average
- **Target:** Issues identified same-day or next-day
- **Timeline:** 6 months post-launch
- **Measurement Method:** Incident analysis

**KPI 4: User Satisfaction**
- **Current:** Unknown (fragmented systems)
- **Target:** > 85% satisfaction with dashboard
- **Timeline:** 3 months post-launch
- **Measurement Method:** User survey (Net Promoter Score)

**KPI 5: Time Savings**
- **Current:** 10-15 hours/week per user on data gathering
- **Target:** 2-3 hours/week (80% reduction)
- **Timeline:** 6 months post-launch
- **Measurement Method:** Time-motion study

### Success Criteria

- [ ] 90% daily active user rate within 3 months
- [ ] < 3 seconds dashboard load time (p95)
- [ ] < 30 seconds to find needed information
- [ ] 85% user satisfaction score
- [ ] 80% reduction in time spent gathering data
- [ ] Zero data inconsistency incidents

---

## Constraints and Assumptions

### Constraints

**Technical Constraints:**
- Must integrate with existing systems (no replacement)
- Limited control over source data refresh rates
- GCP platform restrictions
- Browser compatibility (Chrome, Edge, Safari latest 2 versions)

**Business Constraints:**
- Budget: $150K for dashboard development (part of $500K total)
- Timeline: MVP by Q4 2025
- Cannot modify Appian or Clearwater systems

**Regulatory Constraints:**
- Performance data must be accurate (no approximations)
- Audit trail of dashboard access required
- Data residency in Hong Kong

### Assumptions

1. **Assumption:** Appian webhooks will be reliable 95%+ of the time
   - **Impact if incorrect:** Stale onboarding data, polling only
   - **Validation method:** Test with Appian team in staging

2. **Assumption:** Clearwater data available by 9 AM HKT daily
   - **Impact if incorrect:** Dashboard shows stale data in morning
   - **Validation method:** Confirm SLA with Clearwater

3. **Assumption:** Users have sufficient screen size (minimum 1280x720)
   - **Impact if incorrect:** Dashboard may not render properly
   - **Validation method:** IT asset inventory review

4. **Assumption:** Mobile users primarily on tablets, not phones
   - **Impact if incorrect:** Need additional phone-optimized views
   - **Validation method:** User survey

### Dependencies

- **Dependency 1:** Appian API access and webhook configuration
  - Status: In Progress (webhook setup pending)
  - Owner: HSBC Appian Team

- **Dependency 2:** Clearwater data pipeline operational
  - Status: Complete
  - Owner: Data Engineering Team

- **Dependency 3:** Qlik Sense SSO configuration
  - Status: In Progress
  - Owner: HSBC BI Team

---

## Risks and Mitigation

| Risk | Probability | Impact | Mitigation Strategy | Owner |
|------|------------|--------|---------------------|-------|
| Appian webhook reliability issues | Medium | Medium | Implement polling fallback, cache recent data | Technical Lead |
| Clearwater data delays | Medium | High | Show data timestamp, allow users to work with T+2 data | Product Manager |
| Dashboard performance at scale | Medium | Medium | Implement caching, pagination, lazy loading | Technical Lead |
| User adoption resistance | Low | Medium | Training, champions program, executive sponsorship | Product Manager |
| Mobile compatibility issues | Low | Low | Responsive design testing, progressive enhancement | UX Designer |
| Data inconsistency across views | Low | High | Single source of truth pattern, cache invalidation strategy | Technical Lead |

---

## Out of Scope

- **Advanced analytics** - Beyond MVP, Qlik handles advanced needs
- **Dashboard builder** - No end-user dashboard creation in MVP
- **Real-time collaboration** - No chat or commenting in MVP
- **Historical data warehouse** - Limited to 3 years in MVP
- **Custom widgets** - Standard widgets only in MVP
- **Third-party integrations** - HSBC systems only in MVP

---

## Open Questions

1. **Question:** Should executives have a separate executive dashboard?
   - **Decision Needed By:** 2025-10-15
   - **Owner:** Product Manager
   - **Status:** Under discussion with executive sponsors

2. **Question:** What level of customization should users have?
   - **Decision Needed By:** 2025-10-20
   - **Owner:** UX Designer
   - **Status:** Awaiting user research feedback

---

## Approval and Sign-off

| Role | Name | Status | Date | Comments |
|------|------|--------|------|----------|
| Operations Manager | David Wong | Approved | 2025-09-20 | Requirements meet operational needs |
| Investment Team Lead | Sarah Chen | Approved | 2025-09-18 | Performance visibility requirements satisfied |
| Product Manager | Lisa Tan | Approved | 2025-09-20 | Aligns with product vision |
| Technical Lead | David Kim | Approved | 2025-09-19 | Technical feasibility confirmed |

---

## References

- [HSBC Client Portal Technical Requirements](../../hsbc-tech-doc.md)
- [Appian Integration Documentation](internal-link)
- [Clearwater API Guide](internal-link)
- [Dashboard Design Principles](internal-link)

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-09-12 | Product Team | Initial draft |
| 1.5 | 2025-09-18 | Product Team | Added KPI dashboard requirements |
| 2.0 | 2025-10-07 | Product Team | Final version with all stakeholder approvals |
