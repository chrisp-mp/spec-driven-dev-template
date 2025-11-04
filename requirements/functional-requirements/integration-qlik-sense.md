---
# Document Metadata
title: "Functional Requirement: Qlik Sense Integration"
status: draft
version: 1.0
author: Project Team
created: 2025-10-23
last_updated: 2025-10-23
reviewers:
  - Wilson C W TAI (Lead Solution Architect)
  - Jason Morrissey (Initiative Lead)
  - HSBC BI Team
  - HSBC Analytics Team
related_docs:
  - requirements/business-requirements/client-portal-mvp.md
  - requirements/business-requirements/user-personas-am.md
  - requirements/business-requirements/GAP-ANALYSIS.md
  - requirements/functional-requirements/integration-clearwater.md
  - requirements/functional-requirements/integration-appian.md
  - requirements/functional-requirements/integration-seismic.md

# Integration Metadata
integration:
  system_name: "Qlik Sense"
  vendor: "Qlik Technologies Inc."
  purpose: "Business intelligence and analytics dashboards"
  criticality: "Medium - MVP Important"
  integration_type: "Embedded Iframe + SSO (Hybrid option: Custom Charts + API)"
  data_flow: "Read-Only (Portal reads from Qlik)"
  mvp_priority: "Important"
---

# Functional Requirement: Qlik Sense Integration

## Executive Summary

### Purpose
This document defines the functional requirements for integrating Qlik Sense business intelligence platform with the HSBC Asset Management Client Portal. Qlik Sense provides interactive analytics dashboards for performance attribution, risk analysis, portfolio analytics, and operational KPIs. Integration enables portal users to access advanced analytics without navigating to a separate Qlik system.

### Integration Overview

**System:** Qlik Sense (Business Intelligence and Analytics Platform)
**Primary Function:** Interactive analytics dashboards and data visualization
**Integration Type:** Embedded Iframe + SSO (Primary), Custom Charts + API (Alternative)
**MVP Criticality:** Medium - Important for advanced analytics users
**Expected MVP Delivery:** Q4 2025

**Key Capabilities Exposed:**
- Performance attribution dashboards
- Risk analytics (VaR, tracking error, concentration risk)
- Portfolio analytics (holdings, sector allocation, geography)
- Operational KPIs (mandate count, AUM trends, client metrics)
- Custom client-specific dashboards
- Ad-hoc data exploration and drill-down

### Integration Architecture Decision

After evaluating three integration approaches, this document recommends a **Phased Approach**:
- **MVP (Q4 2025):** Embedded Iframe + SSO for fast delivery with full Qlik functionality
- **Post-MVP (H1 2026):** Evaluate migration to Custom Charts + API for tighter integration and mobile optimization

---

## Business Context

### Current State (Pre-Portal)

**How analytics and dashboards work today:**

1. **Separate Qlik Login**
   - Analytics users must log into Qlik Sense separately
   - Client Relations and Portfolio Managers have Qlik licenses
   - Not all staff have Qlik access (expensive licenses)
   - Mobile access to Qlik limited (native Qlik mobile app or responsive web)

2. **Fragmented Analytics Access**
   - Performance data in Clearwater
   - Risk analytics in Qlik Sense
   - Operational KPIs in Qlik Sense
   - Client data in MS Dynamics
   - No unified analytics dashboard combining all data sources

3. **Limited Client Access**
   - Clients cannot access Qlik dashboards directly
   - Client Relations must screenshot Qlik dashboards and email to clients
   - No self-service analytics for clients
   - Static reports only (no interactivity)

4. **Manual Dashboard Sharing**
   - Client Relations exports Qlik dashboard as PDF
   - Emails PDF to client
   - Client cannot interact with data (no drill-down, filtering)
   - PDF exports quickly become outdated

5. **Complex Navigation**
   - Portfolio Director uses multiple systems daily:
     - Portal for mandate overview
     - Clearwater for performance data
     - Qlik for attribution analysis
     - MS Dynamics for client data
   - Context switching between systems reduces productivity

### Pain Points

**For Portfolio Directors:**
- Must log into Qlik separately to view attribution dashboards
- Cannot see analytics in context of client/mandate (must switch between portal and Qlik)
- Difficult to share interactive dashboards with clients (only static PDFs)
- Mobile access limited (Qlik mobile app requires separate installation)

**For Operations Managers:**
- Operational KPI dashboards (mandate pipeline, onboarding SLAs) exist in Qlik but not accessible to all staff
- Cannot embed KPI dashboards in portal for quick reference
- Must manually compile KPI reports for management

**For Clients (Institutional Investors):**
- Cannot access interactive analytics dashboards
- Receive static PDF reports with limited detail
- Cannot drill down into performance attribution by sector, geography, security
- Cannot explore portfolio holdings interactively

**For BI Team:**
- Maintain separate Qlik environment with separate user management
- Difficult to track which dashboards are most used
- Cannot leverage portal's unified authentication (SSO)
- Qlik license costs high ($1,000-1,500/user/year for enterprise tier)

### Desired Future State (With Portal Integration)

**Unified Analytics Experience:**
- Portal displays Qlik dashboards embedded inline
- Seamless SSO (no separate Qlik login required)
- Dashboards appear within portal context (client profile, mandate detail page)
- Mobile-optimized dashboard viewing

**Contextual Analytics:**
- Client detail page shows client-specific performance dashboard
- Mandate detail page shows mandate-specific attribution analysis
- Dashboard filters automatically set based on portal context (client ID, mandate ID)
- No manual filtering required by users

**Self-Service Client Analytics:**
- Clients can access simplified analytics dashboards directly in portal
- Interactive charts allow drill-down and exploration
- Real-time data (same dashboards as internal users, filtered to client's mandates only)
- Reduced Client Relations workload (no manual PDF generation)

**Operational Dashboards:**
- Operations Manager homepage shows KPI dashboard (mandate pipeline, SLA compliance)
- Real-time updates (dashboard refreshes automatically)
- Drillable KPIs (click on SLA breach count → see list of affected mandates)

**Reduced License Costs:**
- Fewer full Qlik licenses required (only dashboard developers need full access)
- Most users access via embedded dashboards (consumption-based pricing or included in portal)
- ROI: License savings offset integration development cost

---

## Integration Architecture Decision

### Options Evaluated

#### Option 1: Embedded Iframe + SSO (Recommended for MVP)

**Approach:**
- Embed Qlik Sense dashboards directly in portal via iframe
- SSO integration using JWT or Ticket Authentication
- Qlik dashboards display within portal UI chrome (navigation, header, footer)
- Portal passes context parameters to Qlik (client ID, mandate ID) for automatic filtering

**Pros:**
- ✅ Fast implementation (2-4 weeks)
- ✅ Full Qlik feature set available (all chart types, drill-down, filtering)
- ✅ Qlik maintains and updates dashboards (no portal development for new charts)
- ✅ Native Qlik performance optimizations (in-memory engine)
- ✅ Proven integration pattern (many enterprises use iframe embedding)
- ✅ Supports advanced Qlik features (selections, bookmarks, collaborative analytics)
- ✅ Dashboard developers continue using Qlik native tools (no retraining)

**Cons:**
- ❌ Inconsistent user experience (Qlik UI embedded within portal UI)
- ❌ Limited customization of Qlik UI (styling, branding)
- ❌ Mobile responsiveness depends on Qlik native responsive design
- ❌ Iframe performance issues possible (nested scrolling, slower load times)
- ❌ Cannot combine Qlik charts with non-Qlik portal UI elements easily
- ❌ Licensing model may still require per-user licenses (depends on Qlik agreement)

**Technical Feasibility:** High
**Implementation Effort:** Low (2-4 weeks)
**Licensing Cost:** Medium-High (depends on Qlik licensing model: named users vs capacity-based)

**MVP Implementation Details:**

1. **SSO Configuration**
   - Portal authenticates user (HSBC SSO/MFA)
   - Portal generates JWT token or Qlik Ticket with user identity and attributes
   - Portal embeds Qlik dashboard URL with ticket: `https://qlik.hsbc.com/sense/app/ABC123/sheet/XYZ789?qlikTicket=abc123`
   - Qlik validates ticket and grants session access
   - User sees dashboard without separate login

2. **Context Parameter Passing**
   - Portal constructs iframe URL with context parameters:
     - Client ID: `&client_id=CLIENT-12345`
     - Mandate ID: `&mandate_id=MANDATE-67890`
     - Date Range: `&date_from=2025-01-01&date_to=2025-09-30`
   - Qlik dashboard uses parameters for automatic filtering (selections)
   - User sees pre-filtered dashboard relevant to current context

3. **Iframe Embedding**
   - Portal displays iframe with Qlik dashboard:
     ```html
     <iframe
       src="https://qlik.hsbc.com/sense/app/ABC123/sheet/XYZ789?qlikTicket=abc123&client_id=CLIENT-12345"
       width="100%"
       height="800px"
       frameborder="0"
       style="border: none;"
       allow="fullscreen"
     ></iframe>
     ```
   - Portal provides "Fullscreen" button to expand dashboard
   - Portal provides "Open in Qlik" link for power users

4. **Dashboard Catalog**
   - Portal maintains catalog of available Qlik dashboards:
     - Performance Attribution
     - Risk Analytics
     - Portfolio Analytics
     - Operational KPIs
     - Custom Client Dashboards
   - Each catalog entry includes: Dashboard Name, Qlik App ID, Sheet ID, Description, Target Users
   - Portal dynamically constructs iframe URLs based on catalog

---

#### Option 2: Custom Charts with Qlik API (Advanced Integration)

**Approach:**
- Build custom chart components in portal using Qlik Capability APIs (JavaScript)
- Retrieve data from Qlik via APIs
- Render charts using portal's charting library (Chart.js, D3.js, Plotly)
- Full control over UI/UX, styling, and interactivity

**Pros:**
- ✅ Fully customized UX matching portal design language
- ✅ Seamless integration with portal UI (no iframe boundaries)
- ✅ Mobile-optimized custom responsive design
- ✅ Can combine Qlik data with data from other sources (Clearwater, Dynamics)
- ✅ Lower licensing costs (Qlik Capability APIs may use consumption-based pricing)
- ✅ Advanced interactions (e.g., click chart → navigate to related portal page)

**Cons:**
- ❌ High initial development effort (3-6 months)
- ❌ Requires Qlik Capability API access and JavaScript expertise
- ❌ Must maintain custom chart code for new chart types
- ❌ Portal team responsible for chart functionality (not Qlik)
- ❌ May not support all advanced Qlik features (complex selections, set analysis)
- ❌ Data model complexity (must understand Qlik data structure and hypercubes)

**Technical Feasibility:** Medium (requires Qlik Capability API expertise)
**Implementation Effort:** High (3-6 months)
**Licensing Cost:** Lower (Qlik Capability APIs use consumption-based pricing in some agreements)

---

#### Option 3: Hybrid Approach (Iframe for Complex, Custom for Simple)

**Approach:**
- **Complex Dashboards:** Embed via iframe (attribution analysis, risk dashboards)
- **Simple KPIs:** Build custom charts using Qlik APIs (operational KPIs, single metrics)
- **Best of Both Worlds:** Fast MVP with iframe, enhanced UX for frequently used simple charts

**Pros:**
- ✅ Balanced approach - fast MVP delivery, enhanced UX where it matters most
- ✅ Complex dashboards leverage full Qlik power (iframe)
- ✅ Simple KPIs integrated seamlessly into portal (custom charts)
- ✅ Can migrate additional charts from iframe to custom over time (phased approach)

**Cons:**
- ⚠️ Dual maintenance (iframe integration + custom chart code)
- ⚠️ Inconsistent UX (some charts embedded, some native)
- ⚠️ Complexity in deciding which dashboards to embed vs rebuild

**Technical Feasibility:** Medium-High
**Implementation Effort:** Medium (2-3 months for MVP with both approaches)
**Licensing Cost:** Medium

---

### Selected Approach: Phased Implementation

**Phase 1 - MVP (Q4 2025): Embedded Iframe + SSO (Option 1)**

**Rationale:**
1. **Fast Time to Market:** MVP deadline Q4 2025 requires fast implementation (2-4 weeks)
2. **Full Qlik Functionality:** Users need advanced analytics features (drill-down, selections, set analysis)
3. **Zero Dashboard Redevelopment:** Existing Qlik dashboards can be reused immediately
4. **Proven Pattern:** Many enterprises successfully use iframe embedding (low risk)
5. **Dashboard Developer Continuity:** BI team continues using familiar Qlik tools

**MVP Scope:**
- SSO integration (JWT or Ticket Authentication)
- Iframe embedding for 5 key dashboards:
  1. Performance Attribution (Portfolio Directors)
  2. Risk Analytics (Risk Managers)
  3. Portfolio Analytics (Portfolio Directors)
  4. Operational KPIs (Operations Managers)
  5. Client Performance Summary (Client Relations + Clients)
- Context parameter passing (client ID, mandate ID, date range)
- Dashboard catalog in portal (list of available dashboards)
- "Open in Qlik" link for power users
- Mobile-responsive iframe sizing

**Phase 2 - Post-MVP (H1 2026): Evaluate Custom Charts for High-Value Use Cases (Option 3)**

**Candidates for Custom Chart Migration:**
- **Operational KPI Dashboard:** Simple metrics (mandate count, AUM, SLA compliance) suitable for custom gauge/chart components
- **Client Performance Summary:** Client-facing dashboard benefits from portal-native UX (no Qlik branding)
- **Homepage KPI Cards:** Small KPI widgets on portal homepage (requires tight integration)

**Evaluation Criteria:**
- Dashboard complexity (simple metrics vs complex analytics)
- Usage frequency (homepage KPIs used daily → high value for custom)
- Mobile usage (mobile users benefit from custom responsive design)
- Licensing cost (if custom reduces license requirements)

**Decision Point:** Month 3 post-MVP, based on user feedback and licensing costs

---

## Use Cases

### Use Case 1: View Performance Attribution Dashboard

**Actor:** Sarah Chen (Portfolio Director)
**Goal:** Analyze performance attribution for APAC Equity Mandate to understand sources of outperformance
**Frequency:** Weekly (after performance data refresh)
**Priority:** High

**Preconditions:**
- Sarah is authenticated in portal
- Sarah has permission to access attribution dashboards
- Qlik SSO is configured and operational
- Clearwater performance data has been loaded into Qlik (nightly ETL)

**Main Flow:**

1. **Navigate to Mandate Detail Page**
   - Sarah navigates to Portal → Client Profile (ABC Corporation) → Mandates Tab
   - Sarah clicks on "APAC Equities Mandate - Class A"
   - Portal displays mandate detail page

2. **Navigate to Analytics Tab**
   - Mandate detail page shows tabs: Overview | Performance | Holdings | Analytics | Documents
   - Sarah clicks "Analytics" tab
   - Portal displays analytics page with embedded dashboards

3. **View Dashboard List**
   - Portal displays list of available analytics dashboards:
     - 📊 **Performance Attribution** - Analyze sources of performance vs benchmark
     - 📈 **Risk Analytics** - VaR, tracking error, risk attribution
     - 📋 **Portfolio Analytics** - Holdings, sector allocation, geography
     - 🔍 **Style Analysis** - Growth vs value, large vs small cap
   - Sarah clicks "Performance Attribution"

4. **Portal Generates SSO Token**
   - Portal backend generates Qlik JWT token or Ticket:
     ```json
     {
       "sub": "sarah.chen@hsbc.com",
       "name": "Sarah Chen",
       "email": "sarah.chen@hsbc.com",
       "groups": ["Portfolio Directors", "APAC Equities Team"],
       "context": {
         "clientId": "CLIENT-12345",
         "mandateId": "MANDATE-67890",
         "dateFrom": "2025-01-01",
         "dateTo": "2025-09-30"
       },
       "exp": 1729700000
     }
     ```
   - Portal signs JWT with shared secret
   - Portal constructs iframe URL with token

5. **Display Embedded Dashboard**
   - Portal displays iframe with Qlik Performance Attribution dashboard:
     - URL: `https://qlik.hsbc.com/sense/single/?appid=ABC123&sheet=PERF-ATTR&opt=currsel&qlikTicket=xyz789&clientId=CLIENT-12345&mandateId=MANDATE-67890`
     - Iframe dimensions: 100% width, 800px height
     - Portal UI chrome (header, navigation) remains visible above iframe
     - Qlik dashboard loads within iframe (2-3 seconds)

6. **Qlik Validates SSO Token**
   - Qlik receives request with ticket parameter
   - Qlik validates JWT signature using shared secret
   - Qlik extracts user identity and context parameters
   - Qlik creates session for Sarah
   - Qlik loads dashboard and applies context filters (client ID, mandate ID, date range)

7. **Sarah Views Pre-Filtered Dashboard**
   - Dashboard displays performance attribution for APAC Equities Mandate (Q1-Q3 2025)
   - Key metrics visible:
     - **Portfolio Return:** +8.2%
     - **Benchmark Return:** +7.5%
     - **Active Return:** +0.7% (70 bps outperformance)
   - Attribution breakdown (waterfall chart):
     - Stock Selection: +0.5%
     - Sector Allocation: +0.3%
     - Currency Effect: -0.1%
   - Sector attribution table:
     - Technology: +0.4% (overweight + stock selection)
     - Financials: -0.2% (underweight detracted)
     - Industrials: +0.3%

8. **Sarah Drills Down by Sector**
   - Sarah clicks on "Technology" sector in attribution table
   - Qlik dashboard updates to show security-level attribution within Technology
   - Dashboard displays top contributors:
     - TSMC (Taiwan Semiconductor): +0.15%
     - Samsung Electronics: +0.10%
     - Alibaba: +0.08%
   - Sarah can see individual security performance and weights

9. **Sarah Changes Date Range**
   - Sarah wants to see Q3 only (vs full YTD)
   - Sarah uses Qlik date range selector within iframe
   - Qlik dashboard re-calculates attribution for Q3 2025 only
   - Dashboard updates (no page refresh)

10. **Sarah Exports Dashboard to PDF**
    - Sarah clicks "Export" button within Qlik dashboard
    - Qlik generates PDF of current dashboard view
    - Browser downloads: "Performance_Attribution_APAC_Equities_Q3_2025.pdf"
    - Sarah can email PDF to client or attach to meeting notes

**Alternative Flows:**

**Alt 1: Open Dashboard in Fullscreen**
- Sarah clicks "Fullscreen" button in portal (above iframe)
- Portal expands iframe to fullscreen mode (hides portal header/navigation)
- Qlik dashboard uses entire screen area
- Sarah presses ESC key to exit fullscreen

**Alt 2: Open Dashboard in Native Qlik**
- Sarah wants to use advanced Qlik features (e.g., bookmarks, storytelling)
- Sarah clicks "Open in Qlik Sense" link in portal
- Portal opens new browser tab: `https://qlik.hsbc.com/sense/app/ABC123/sheet/PERF-ATTR`
- Qlik native interface loads with full menu, toolbar, sheet navigator
- Sarah's session continues (SSO token still valid)

**Alt 3: Switch to Different Dashboard**
- While viewing Performance Attribution, Sarah wants to see Risk Analytics
- Sarah clicks browser back button (returns to analytics page dashboard list)
- Sarah clicks "Risk Analytics"
- Portal embeds different Qlik dashboard (Risk Analytics sheet)
- Context parameters remain the same (client ID, mandate ID, date range)

**Alt 4: View Dashboard on Mobile**
- Sarah accesses portal on tablet (iPad) during client meeting
- Sarah navigates to Analytics tab
- Portal displays iframe with responsive sizing (100% width, adaptive height)
- Qlik dashboard adapts to mobile screen (Qlik Sense has built-in responsive design)
- Sarah can interact with charts using touch gestures (pinch-zoom, swipe)

**Exception Flows:**

**Error 1: Qlik System Down**
- Sarah clicks "Performance Attribution"
- Portal generates SSO token and constructs iframe URL
- Qlik server is down (maintenance window)
- Iframe attempts to load, times out after 10 seconds
- Portal displays error in iframe area:
  - "⚠️ Analytics dashboard temporarily unavailable. Please try again in a few minutes."
  - "Last known status: Maintenance scheduled 2am-3am HKT"
- Portal provides "Retry" button

**Error 2: SSO Token Expired**
- Sarah has dashboard open for 2 hours (token expires after 1 hour)
- Sarah tries to interact with dashboard (change date range)
- Qlik detects expired token
- Qlik displays error: "Session expired. Please refresh."
- Sarah refreshes page
- Portal generates new token, dashboard reloads

**Error 3: Missing Permissions**
- Sarah attempts to view dashboard for mandate outside her region (EMEA mandate)
- Portal generates SSO token with Sarah's groups: ["APAC Equities Team"]
- Qlik receives token, checks permissions
- Qlik determines Sarah doesn't have access to EMEA mandate data
- Qlik displays error within iframe: "Access Denied - You do not have permission to view this mandate"
- Portal logs access attempt for audit

**Error 4: Dashboard Not Found**
- Portal dashboard catalog references Qlik App ID that no longer exists (dashboard deleted by BI team)
- Portal constructs iframe URL with invalid App ID
- Qlik returns 404 Not Found
- Iframe displays error: "Dashboard not found"
- Portal displays user-friendly message:
  - "❌ This dashboard is no longer available. It may have been replaced or removed."
  - "Please contact BI team (bi-team@hsbc.com) for assistance."

**Error 5: Context Parameter Invalid**
- Portal passes invalid mandate ID (typo in database)
- Qlik dashboard loads but finds no data matching mandate ID
- Qlik displays empty dashboard with message: "No data available for selected filters"
- Sarah suspects data issue, contacts Operations team

**Postconditions:**
- Sarah analyzed attribution and identified key drivers of outperformance
- Sarah can communicate findings to client (technology overweight added value)
- Dashboard session logged for audit trail (user, dashboard, timestamp, duration)
- Dashboard usage data tracked for BI team analytics

**Success Criteria:**
- Sarah can access dashboard within 5 seconds of clicking (including SSO token generation and Qlik load time)
- Dashboard displays pre-filtered data matching mandate context (no manual filtering required)
- Drill-down functionality works (sector → security)
- Export to PDF completes within 10 seconds

**Acceptance Criteria:**
- [ ] Analytics tab displays list of available dashboards with descriptions
- [ ] Clicking dashboard triggers SSO token generation
- [ ] Iframe embeds Qlik dashboard with correct URL (App ID, Sheet ID, Ticket)
- [ ] Qlik validates SSO token and grants session access (no separate login prompt)
- [ ] Dashboard displays with context filters applied (client ID, mandate ID, date range)
- [ ] Drill-down interactions work within iframe (click sector → see securities)
- [ ] Date range selector within Qlik updates dashboard data
- [ ] "Fullscreen" button expands iframe to full screen
- [ ] "Open in Qlik" link opens native Qlik interface in new tab
- [ ] Export to PDF works and downloads file
- [ ] Mobile responsive iframe sizing adapts to tablet/phone screens
- [ ] Error messages display clearly when Qlik unavailable or permissions denied
- [ ] Audit trail logs dashboard access (user, dashboard, timestamp, duration)

---

### Use Case 2: View Operational KPI Dashboard (Operations Manager)

**Actor:** David Wong (Operations Manager)
**Goal:** Monitor daily operational KPIs (mandate pipeline, SLA compliance, onboarding status)
**Frequency:** Multiple times daily
**Priority:** High

**Preconditions:**
- David is authenticated in portal with "Operations Manager" role
- David has permission to access operational dashboards
- Qlik SSO is configured
- Operational data (Appian workflows, mandate data) loaded into Qlik (real-time or hourly refresh)

**Main Flow:**

1. **Access Portal Homepage**
   - David logs into portal
   - Portal displays Operations Manager homepage
   - Homepage includes: Welcome message, Quick actions, Recent activity, **KPI Dashboard (Embedded)**

2. **View Embedded KPI Dashboard**
   - Portal homepage includes embedded Qlik KPI dashboard (iframe)
   - Dashboard displays at-a-glance metrics:
     - **Active Mandates:** 127
     - **Total AUM:** HKD 45.2B
     - **Mandates in Onboarding:** 12
     - **SLA Compliance Rate:** 88% (🟡 Below target of 95%)
     - **Avg Onboarding Time:** 26 days (target: 25 days)
     - **Overdue Workflows:** 3 (🔴 Attention needed)
   - KPI cards use color coding: 🟢 Green (on target), 🟡 Amber (at risk), 🔴 Red (breach)

3. **Dashboard Auto-Refresh**
   - Qlik dashboard configured to auto-refresh every 15 minutes
   - David sees updated KPIs without manual refresh
   - Real-time awareness of operational issues

4. **Drill Down on SLA Compliance**
   - David notices SLA Compliance is 88% (below 95% target)
   - David clicks on "SLA Compliance: 88%" KPI card
   - Qlik dashboard navigates to detailed SLA sheet (within same iframe)
   - Detailed sheet shows:
     - SLA compliance trend chart (last 30 days) - declining trend visible
     - Breakdown by onboarding stage (Compliance Approval stage has longest delays)
     - List of mandates currently at risk of SLA breach (3 mandates)

5. **Identify Root Cause**
   - David sees Compliance Approval stage average duration: 7 days (target: 3 days)
   - David identifies bottleneck: Compliance team under-resourced
   - David clicks on individual mandate in at-risk list
   - Qlik dashboard displays mandate-specific details:
     - Mandate Name: "Fixed Income Mandate - XYZ Ltd"
     - Days in Compliance stage: 10 days (7 days overdue)
     - Assigned Approver: David Wong (himself)

6. **Navigate to Portal Workflow Details**
   - David wants to take action on overdue workflow
   - David clicks "View in Portal" button (if available in Qlik dashboard)
   - OR: David manually navigates to Portal → Client Profile → Mandate → Workflow Details
   - Portal displays Appian workflow integration (Use Case from Appian functional requirement)
   - David approves compliance review to unblock workflow

7. **Return to KPI Dashboard**
   - David navigates back to homepage
   - KPI dashboard still embedded (no need to reload)
   - David continues monitoring other KPIs

8. **Share Dashboard with Management**
   - David wants to share KPI dashboard with Operations Director
   - David clicks "Share" button within Qlik dashboard (or portal "Share" button above iframe)
   - Portal/Qlik generates snapshot or scheduled email subscription
   - Operations Director receives daily KPI report via email

**Alternative Flows:**

**Alt 1: Dedicated KPI Dashboard Page**
- Instead of embedded on homepage, David navigates to dedicated "KPI Dashboard" page
- Portal displays full-screen embedded Qlik dashboard (no homepage widgets around it)
- David uses Qlik native navigation between sheets (Overview, SLA Details, AUM Trends, Client Metrics)

**Alt 2: Alert Notification from KPI Dashboard**
- Qlik dashboard has alert configured: If SLA Compliance < 90%, send alert
- Qlik sends webhook or email to portal
- Portal receives alert, creates in-app notification for David
- David sees notification bell icon, clicks to view alert
- Alert includes direct link to KPI dashboard (filtered to show SLA issues)

**Alt 3: Mobile Access**
- David checks KPI dashboard on mobile phone during commute
- Portal mobile view displays simplified KPI dashboard (smaller iframe, adaptive height)
- Key metrics visible: Active Mandates, SLA Compliance, Overdue Workflows
- David can tap on KPI to drill down (Qlik responsive design handles mobile interactions)

**Exception Flows:**

**Error 1: Qlik Data Stale**
- Qlik ETL job fails (data not refreshed from Appian)
- KPI dashboard displays outdated data (last updated: 8am, now 5pm)
- Qlik dashboard shows staleness warning: "⚠️ Data as of 8:00 AM - Live data unavailable"
- David contacts BI team to investigate ETL failure

**Error 2: Qlik System Slow**
- Qlik server under heavy load (many concurrent users)
- Dashboard load time exceeds 10 seconds
- Portal displays loading spinner with message: "Loading dashboard..."
- If exceeds 30 seconds, portal displays timeout error:
  - "⚠️ Dashboard taking longer than usual to load. Please try again or contact support."

**Postconditions:**
- David has visibility into operational KPIs (real-time awareness)
- David identified SLA bottleneck and took corrective action
- Operations Director receives KPI report for management visibility
- Dashboard usage logged for BI team analytics

**Success Criteria:**
- KPI dashboard loads on homepage within 3 seconds
- Auto-refresh updates KPIs every 15 minutes without page reload
- Drill-down from KPI card to detailed sheet works within iframe
- Color-coded KPIs clearly indicate status (green/amber/red)
- Mobile view displays KPIs legibly on small screens

**Acceptance Criteria:**
- [ ] Portal homepage embeds Qlik KPI dashboard via iframe
- [ ] Dashboard displays at-a-glance operational KPIs (Active Mandates, AUM, SLA, Overdue)
- [ ] KPI cards use color coding (green/amber/red) based on targets
- [ ] Auto-refresh configured (every 15 minutes) to update KPIs
- [ ] Clicking KPI card drills down to detailed sheet
- [ ] Detailed sheet shows trend charts, breakdowns, and at-risk lists
- [ ] "View in Portal" button (or manual navigation) links to related portal page (mandate detail, workflow)
- [ ] "Share" button allows emailing dashboard snapshot or subscribing to scheduled reports
- [ ] Mobile responsive iframe adapts to phone/tablet screens
- [ ] Staleness warning displayed if data not refreshed for >2 hours
- [ ] Timeout error displayed if dashboard load exceeds 30 seconds

---

### Use Case 3: Client Self-Service Performance Dashboard

**Actor:** John Smith (Client - ABC Corporation)
**Goal:** View interactive performance dashboard for ABC Corporation's mandates without requesting reports from Client Relations
**Frequency:** Weekly (proactive monitoring)
**Priority:** Medium

**Preconditions:**
- John (client user) is authenticated in portal with "Client" role
- John has permission to access only ABC Corporation's mandate data (row-level security enforced by Qlik)
- Qlik SSO is configured
- Client-facing dashboards exist in Qlik with simplified UI (less complex than internal dashboards)

**Main Flow:**

1. **Access Client Dashboard**
   - John logs into HSBC AM Client Portal
   - Portal displays client dashboard homepage
   - Homepage includes widget: "📊 Performance Dashboard - View your latest performance"
   - John clicks "View Performance Dashboard"

2. **Portal Generates Client SSO Token**
   - Portal backend generates Qlik SSO token with client context:
     ```json
     {
       "sub": "john.smith@client.com",
       "name": "John Smith",
       "email": "john.smith@client.com",
       "groups": ["Clients", "ABC Corporation"],
       "context": {
         "clientId": "CLIENT-12345",
         "allowedMandates": ["MANDATE-67890", "MANDATE-11111"]
       },
       "exp": 1729700000
     }
     ```
   - Portal constructs iframe URL to client-facing Qlik dashboard

3. **Display Client Performance Dashboard**
   - Portal displays iframe with Qlik Client Performance Dashboard:
     - Dashboard simplified UI (no complex Qlik navigation, focused on client needs)
     - Pre-filtered to show only ABC Corporation's mandates
     - No access to other clients' data (row-level security enforced by Qlik)

4. **John Views Portfolio Summary**
   - Dashboard displays summary metrics for ABC Corporation:
     - **Total AUM:** HKD 1.2B
     - **Number of Mandates:** 2 (APAC Equities, Global Fixed Income)
     - **YTD Performance:**
       - APAC Equities: +8.2% (vs benchmark +7.5%, outperformance +70 bps)
       - Global Fixed Income: +4.1% (vs benchmark +3.9%, outperformance +20 bps)
   - Performance trend chart (last 12 months) shows portfolio growth

5. **John Drills Down to Mandate Level**
   - John clicks on "APAC Equities" mandate card
   - Dashboard navigates to mandate-specific view
   - Displays detailed metrics:
     - **Performance:** +8.2% YTD
     - **Benchmark:** +7.5%
     - **Tracking Error:** 1.2% (within target)
     - **Sector Allocation:** Chart shows overweight Technology, underweight Financials
     - **Top 10 Holdings:** Table lists largest positions (TSMC, Samsung, Alibaba...)

6. **John Changes Time Period**
   - John wants to see Q3 performance only
   - John uses time period selector (dropdown: YTD | Q3 | Q2 | Q1 | Last 12 Months)
   - Dashboard updates to show Q3 2025 data
   - Performance: +2.8% in Q3

7. **John Explores Holdings**
   - John clicks on "Holdings" tab within dashboard
   - Dashboard displays holdings table:
     - Security Name | Sector | Country | Weight | Market Value | P&L
   - John can sort by any column (click column header)
   - John can search for specific security (search bar at top of table)

8. **John Exports Performance Report**
   - John wants to share performance with internal investment committee
   - John clicks "Export to PDF" button
   - Qlik generates PDF report: "ABC_Corporation_Performance_Q3_2025.pdf"
   - Browser downloads PDF
   - John emails PDF to colleagues at ABC Corporation

9. **John Subscribes to Weekly Report**
   - John wants to receive performance updates automatically
   - John clicks "Subscribe" button within dashboard
   - Qlik displays subscription form (or portal displays form):
     - **Frequency:** Weekly (every Monday)
     - **Format:** PDF
     - **Delivery:** Email to john.smith@client.com
   - John saves subscription
   - Portal/Qlik sends weekly performance report every Monday morning

**Alternative Flows:**

**Alt 1: Compare Mandates**
- John has 2 mandates (APAC Equities, Global Fixed Income)
- John wants to compare performance side-by-side
- John uses Qlik selections to select both mandates
- Dashboard displays comparison view:
  - Side-by-side performance charts
  - Comparison table (YTD, Q3, Q2, Q1 performance for both)
- John can see which mandate is outperforming

**Alt 2: View Risk Metrics**
- In addition to performance, John wants to see risk
- John clicks "Risk" tab within dashboard
- Dashboard displays:
  - **Value at Risk (VaR):** HKD 12M (1-day, 95% confidence)
  - **Tracking Error:** 1.2%
  - **Volatility:** 8.5% (vs benchmark 8.0%)
  - **Sharpe Ratio:** 1.15
- Risk metrics updated monthly

**Alt 3: Mobile Access**
- John checks performance on mobile phone
- Portal mobile view displays simplified performance dashboard
- Key metrics visible: Total AUM, YTD Performance, Top Mandate Performance
- John can tap to drill down to mandate details
- Qlik responsive design adapts charts to mobile screen

**Exception Flows:**

**Error 1: Unauthorized Data Access Attempt**
- John's colleague at ABC Corporation (Jane Doe) logs into portal using John's credentials (not supposed to, but happens)
- Jane attempts to view performance dashboard
- Portal generates SSO token with John's identity but Jane's IP address (security alert)
- OR: Jane is logged in as herself (separate client user)
- Jane attempts to access XYZ Ltd's performance dashboard (different client)
- Qlik enforces row-level security, detects Jane is not authorized for XYZ Ltd data
- Qlik displays: "Access Denied - You do not have permission to view this data"
- Portal logs unauthorized access attempt

**Error 2: Data Not Available for Period**
- John selects time period "Last 12 Months"
- ABC Corporation's APAC Equities mandate was only onboarded 6 months ago
- Qlik dashboard displays: "Data available from: 2025-04-01 (6 months)"
- Dashboard shows 6 months of data instead of 12

**Error 3: Export Failure**
- John clicks "Export to PDF"
- Qlik PDF generation service is down
- Dashboard displays error: "❌ Unable to generate PDF. Please try again later."
- Portal suggests: "You can screenshot the dashboard or contact your Client Relations Manager for a report."

**Postconditions:**
- John successfully viewed interactive performance dashboard
- John explored holdings and risk metrics
- John exported PDF report for internal sharing
- John subscribed to weekly automated report
- Michelle Lee's workload reduced (no manual report generation needed)

**Success Criteria:**
- John can access dashboard within 5 seconds
- Dashboard displays only ABC Corporation's data (no other clients visible)
- Drill-down and filtering work correctly
- Export to PDF completes within 10 seconds
- Mobile view legible and functional on smartphone

**Acceptance Criteria:**
- [ ] Client users can access performance dashboard from homepage widget
- [ ] Portal generates SSO token with client context (client ID, allowed mandates)
- [ ] Qlik enforces row-level security (clients see only their own data)
- [ ] Dashboard displays summary metrics (Total AUM, mandate count, YTD performance)
- [ ] Clicking mandate card drills down to mandate-specific view
- [ ] Time period selector updates dashboard data (YTD, Q3, Q2, Q1, Last 12 Months)
- [ ] Holdings tab displays sortable, searchable table
- [ ] Risk tab displays risk metrics (VaR, tracking error, volatility)
- [ ] "Export to PDF" generates downloadable report
- [ ] "Subscribe" allows setting up weekly/monthly email reports
- [ ] Unauthorized access attempts blocked and logged
- [ ] Mobile responsive design works on phone/tablet
- [ ] Dashboard UI simplified compared to internal dashboards (less complexity, client-friendly labels)

---

### Use Case 4: Configure Dashboard Catalog (Admin)

**Actor:** BI Team (Qlik Dashboard Administrator)
**Goal:** Maintain catalog of Qlik dashboards available in portal, configure SSO settings, and manage user access
**Frequency:** Monthly (as new dashboards created or updated)
**Priority:** Medium

**Preconditions:**
- BI Team admin is authenticated in portal with "Admin" role
- BI Team has access to Qlik Sense QMC (Qlik Management Console) for app publishing
- Portal admin interface exists for configuring integrations

**Main Flow:**

1. **Access Portal Admin**
   - BI admin navigates to Portal → Admin → Integrations → "Qlik Sense"
   - Portal displays Qlik Sense integration configuration page

2. **View Dashboard Catalog**
   - Portal displays table of configured dashboards:

     | Dashboard Name | Qlik App ID | Sheet ID | Target Users | Status | Actions |
     |----------------|-------------|----------|--------------|--------|---------|
     | Performance Attribution | app-abc123 | sheet-001 | Portfolio Directors | Active | Edit | Delete |
     | Risk Analytics | app-abc123 | sheet-002 | Risk Managers | Active | Edit | Delete |
     | Operational KPIs | app-def456 | sheet-001 | Operations Managers | Active | Edit | Delete |
     | Client Performance | app-ghi789 | sheet-001 | Clients, Client Relations | Active | Edit | Delete |

3. **Add New Dashboard**
   - BI admin clicks "➕ Add Dashboard" button
   - Portal displays dashboard configuration form:
     - **Dashboard Name:** [Text input] "Portfolio Analytics"
     - **Description:** [Text area] "Detailed portfolio holdings, sector allocation, and geography breakdown"
     - **Qlik App ID:** [Text input] "app-jkl012" (copied from Qlik QMC)
     - **Sheet ID:** [Text input] "sheet-003" (copied from Qlik QMC)
     - **Target Users:** [Multi-select] Portfolio Directors, Client Relations
     - **Context Parameters:** [Key-value pairs]
       - clientId: {clientId} (dynamic, passed from portal context)
       - mandateId: {mandateId} (dynamic)
       - dateFrom: {dateFrom} (optional, default: YTD)
       - dateTo: {dateTo} (optional, default: Today)
     - **Icon:** [Dropdown] 📊 Chart | 📈 Trending Up | 📋 Table | 🔍 Search
     - **Status:** [Dropdown] Active | Inactive (Draft)

4. **Configure SSO Settings**
   - BI admin clicks "SSO Configuration" tab
   - Portal displays SSO settings:
     - **Authentication Method:** [Radio] JWT Token | Ticket Authentication
     - **Qlik Virtual Proxy Path:** [Text input] "/sense/single/" (default)
     - **JWT Signing Secret:** [Password input] [Stored in GCP Secret Manager]
     - **Token Expiry:** [Number input] 3600 seconds (1 hour)
     - **Attributes Mapping:** [Table]
       - Qlik Attribute: "userId" → Portal Field: "email"
       - Qlik Attribute: "groups" → Portal Field: "roles"
       - Qlik Attribute: "clientId" → Portal Field: "clientId"
   - BI admin saves SSO configuration
   - Portal validates configuration by generating test token

5. **Test Dashboard Integration**
   - BI admin clicks "Test" button next to "Portfolio Analytics" dashboard entry
   - Portal generates SSO token with test user context:
     - User: admin@hsbc.com
     - Client ID: CLIENT-TEST
     - Mandate ID: MANDATE-TEST
   - Portal opens test window with embedded iframe
   - BI admin verifies:
     - ✅ Dashboard loads within 5 seconds
     - ✅ SSO authentication succeeds (no login prompt)
     - ✅ Context parameters passed correctly (test client/mandate selected)
     - ✅ Dashboard displays data
   - BI admin closes test window

6. **Publish Dashboard**
   - BI admin changes dashboard status from "Inactive (Draft)" to "Active"
   - Portal saves configuration
   - Dashboard now appears in portal's analytics page for target users (Portfolio Directors, Client Relations)

7. **Configure Row-Level Security (In Qlik)**
   - BI admin navigates to Qlik QMC separately
   - BI admin creates Section Access table in Qlik app:
     ```
     Section Access;
     LOAD * INLINE [
       ACCESS, USERID, CLIENTID
       USER, sarah.chen@hsbc.com, *
       USER, michelle.lee@hsbc.com, *
       USER, john.smith@client.com, CLIENT-12345
     ];
     Section Application;
     ```
   - This ensures clients can only see their own data (row-level security)
   - BI admin publishes app in Qlik
   - Portal integration automatically leverages Qlik's row-level security

8. **Monitor Dashboard Usage**
   - BI admin clicks "Usage Analytics" tab
   - Portal displays dashboard usage metrics:
     - **Most Viewed Dashboard:** Performance Attribution (1,234 views this month)
     - **Least Viewed Dashboard:** Style Analysis (23 views this month)
     - **Average Load Time:** 2.8 seconds
     - **SSO Success Rate:** 99.7%
   - BI admin can identify underutilized dashboards and optimize catalog

**Alternative Flows:**

**Alt 1: Update Existing Dashboard**
- Qlik dashboard updated (new visualizations added)
- BI admin edits dashboard entry in portal catalog
- Updates description or target users
- No need to update App ID/Sheet ID (URL remains same)
- Changes reflected immediately for all users

**Alt 2: Deprecate Old Dashboard**
- BI admin wants to remove outdated dashboard
- BI admin changes status from "Active" to "Inactive (Deprecated)"
- Dashboard no longer appears in portal analytics page
- Existing iframe links display deprecation message: "This dashboard has been replaced. Use [New Dashboard] instead."

**Alt 3: Bulk Import Dashboards**
- BI admin has 20 dashboards to configure
- BI admin clicks "Bulk Import" button
- BI admin uploads CSV file with dashboard metadata:
   ```csv
   Dashboard Name,Qlik App ID,Sheet ID,Target Users,Status
   Performance Attribution,app-abc123,sheet-001,Portfolio Directors,Active
   Risk Analytics,app-abc123,sheet-002,Risk Managers,Active
   ...
   ```
- Portal imports all 20 dashboards at once
- BI admin reviews and publishes

**Exception Flows:**

**Error 1: Invalid Qlik App ID**
- BI admin enters incorrect App ID: "app-xxx999"
- BI admin clicks "Test" button
- Portal attempts to generate iframe URL with invalid App ID
- Qlik returns 404 Not Found
- Portal displays error: "❌ Invalid App ID. Dashboard not found in Qlik. Please verify App ID in Qlik QMC."

**Error 2: SSO Configuration Error**
- BI admin enters incorrect JWT signing secret
- BI admin clicks "Test"
- Portal generates JWT token with wrong secret
- Qlik receives token, signature validation fails
- Qlik returns 401 Unauthorized
- Portal displays error: "❌ SSO authentication failed. Please verify JWT signing secret matches Qlik configuration."

**Error 3: Context Parameter Mismatch**
- BI admin configures context parameter: "clientId: {customerId}"
- Portal field is actually "clientId", not "customerId" (typo)
- BI admin tests dashboard
- Dashboard loads but context filter doesn't work (no data displayed)
- BI admin reviews configuration, corrects parameter name

**Postconditions:**
- Dashboard catalog updated with new or modified dashboards
- SSO configuration validated and working
- Row-level security enforced by Qlik
- Portal users can access new dashboards
- Usage analytics tracked for optimization

**Success Criteria:**
- BI admin can add new dashboard in <5 minutes
- Test functionality validates SSO and dashboard load
- Dashboard appears in portal immediately after publishing
- Row-level security enforced correctly (clients see only their data)

**Acceptance Criteria:**
- [ ] Admin interface displays dashboard catalog table
- [ ] "Add Dashboard" form includes all required fields (Name, App ID, Sheet ID, Target Users)
- [ ] SSO configuration page allows selecting authentication method (JWT or Ticket)
- [ ] JWT signing secret stored securely (GCP Secret Manager, not plaintext in database)
- [ ] "Test" button generates test iframe and validates SSO authentication
- [ ] Dashboard status toggle (Active/Inactive) controls visibility in portal
- [ ] Context parameter configuration supports dynamic values (e.g., {clientId})
- [ ] Usage analytics display view counts, load times, SSO success rates
- [ ] Bulk import supports CSV upload for multiple dashboards
- [ ] Error messages clearly indicate configuration issues (invalid App ID, wrong secret, etc.)
- [ ] Row-level security enforced by Qlik (portal passes user/client context, Qlik filters data)

---

### Use Case 5: Troubleshoot Dashboard Loading Issue

**Actor:** IT Support Team
**Goal:** Investigate and resolve issue where embedded Qlik dashboard fails to load for user
**Frequency:** Ad-hoc (when issues reported)
**Priority:** Medium

**Preconditions:**
- User (Sarah Chen) reports: "Performance Attribution dashboard not loading - blank screen"
- IT Support has access to portal logs, Qlik QMC, and diagnostic tools

**Main Flow:**

1. **Receive User Report**
   - Sarah submits support ticket via portal: "Performance Attribution dashboard shows blank screen. Error message: 'Dashboard loading failed.'"
   - IT Support receives ticket in queue

2. **Reproduce Issue**
   - IT Support logs into portal as test user with similar permissions as Sarah
   - Navigates to Analytics → Performance Attribution
   - Observes: Dashboard iframe displays loading spinner indefinitely, then times out with error

3. **Check Portal Logs**
   - IT Support accesses GCP Cloud Logging
   - Filters logs: Application: Portal | Time: Last 1 hour | Severity: Error
   - Identifies relevant log entry:
     ```
     [2025-10-23 10:15:32] ERROR: Qlik SSO token generation failed
     User: sarah.chen@hsbc.com
     Error: JWT signing secret not found in Secret Manager
     Stack trace: [...]
     ```

4. **Identify Root Cause**
   - IT Support identifies issue: JWT signing secret expired or deleted from GCP Secret Manager
   - This affects all users attempting to access Qlik dashboards

5. **Verify Secret Manager Configuration**
   - IT Support accesses GCP Secret Manager
   - Searches for secret: "qlik-jwt-signing-secret"
   - Finds: Secret was rotated yesterday (security policy), but portal configuration not updated

6. **Update Portal Configuration**
   - IT Support accesses Portal Admin → Integrations → Qlik Sense → SSO Configuration
   - Updates "JWT Signing Secret" field with new secret value from Secret Manager
   - Saves configuration
   - Portal validates new secret by generating test token and verifying signature

7. **Test Dashboard Load**
   - IT Support refreshes Performance Attribution dashboard page
   - Dashboard now loads successfully within 3 seconds
   - SSO authentication succeeds with new secret

8. **Notify User**
   - IT Support sends email to Sarah:
     ```
     Hi Sarah,

     We've resolved the issue with the Performance Attribution dashboard. The problem was caused by a recent security update that required reconfiguration.

     The dashboard should now work correctly. Please try again and let us know if you encounter any further issues.

     Thank you for reporting this issue.

     IT Support Team
     ```

9. **Document Issue**
   - IT Support updates internal knowledge base:
     - **Issue:** Qlik dashboard iframe not loading, SSO authentication failure
     - **Root Cause:** JWT signing secret rotated but portal configuration not updated
     - **Resolution:** Update portal SSO configuration with new secret from Secret Manager
     - **Prevention:** Automate secret rotation process, configure portal to pull secret from Secret Manager dynamically (no manual update needed)

10. **Implement Prevention**
    - IT Support creates task for development team: "Automate JWT secret rotation for Qlik integration"
    - Dev team implements: Portal retrieves secret from Secret Manager on-demand (no cached secrets)
    - Prevents future recurrence of this issue

**Alternative Flows:**

**Alt 1: Issue Specific to One User**
- IT Support tests as different user (Michelle Lee)
- Dashboard loads successfully for Michelle
- Issue isolated to Sarah's account
- IT Support checks Sarah's permissions in Qlik QMC
- Finds Sarah's Qlik user account disabled (left APAC team, moved to EMEA)
- IT Support enables account or updates permissions
- Dashboard loads for Sarah

**Alt 2: Qlik Server Down**
- IT Support checks portal logs: No portal errors
- IT Support accesses Qlik QMC: Cannot connect, server down
- IT Support contacts Qlik infrastructure team
- Infrastructure team restarts Qlik services
- Dashboard loads after Qlik services resume

**Alt 3: Network Issue (Firewall)**
- IT Support checks portal logs: Iframe load timeout
- IT Support checks network logs: Connection to qlik.hsbc.com blocked by firewall
- IT Support contacts Network team
- Network team adds firewall exception for portal server → Qlik server
- Dashboard loads after firewall rule updated

**Exception Flows:**

**Error 1: Cannot Reproduce Issue**
- IT Support attempts to reproduce issue but dashboard loads successfully
- IT Support suspects transient network issue or Sarah's local browser problem
- IT Support asks Sarah to:
  - Clear browser cache
  - Try different browser (Chrome vs Safari)
  - Try on different device (desktop vs laptop)
- Issue may resolve itself (transient problem)

**Error 2: Multiple Root Causes**
- IT Support identifies JWT secret issue, fixes it
- Dashboard still doesn't load
- IT Support continues investigation, finds secondary issue: Qlik app published to wrong stream (not accessible to portal service account)
- IT Support asks BI team to republish app to correct stream
- Dashboard loads after both fixes applied

**Postconditions:**
- Dashboard loading issue resolved
- User can access dashboard successfully
- Root cause documented for knowledge base
- Prevention measures implemented to avoid recurrence

**Success Criteria:**
- IT Support can diagnose issue within 15 minutes
- Resolution time <1 hour for common issues (configuration errors)
- User receives notification when issue resolved

**Acceptance Criteria:**
- [ ] Portal logs provide detailed error messages for troubleshooting (SSO failures, timeouts, permissions)
- [ ] IT Support can access portal admin interface to verify configuration
- [ ] Test functionality in portal admin allows validating SSO and dashboard load
- [ ] Secret Manager integration supports dynamic secret retrieval (no manual updates needed after rotation)
- [ ] Portal displays user-friendly error messages (not technical stack traces) in iframe when dashboard fails
- [ ] Monitoring alerts notify IT Support proactively when Qlik integration issues occur (e.g., SSO failure rate >5%)
- [ ] Knowledge base documents common issues and resolutions

---

## Integration Method

### MVP Implementation: Embedded Iframe + SSO

#### Architecture Overview

```
┌─────────────────┐                              ┌─────────────────┐
│                 │   1. User clicks "Analytics"  │                 │
│  Client Portal  │──────────────────────────────>│  Portal Backend │
│   (Frontend)    │                               │                 │
│                 │<──────────────────────────────│                 │
│                 │   2. Generate SSO Token (JWT) │                 │
└─────────────────┘                               └─────────────────┘
         │                                                 │
         │ 3. Embed Iframe                                │
         │    with Token                                  │
         ▼                                                 │
┌─────────────────┐                                       │
│                 │   4. Request Dashboard with Token     │
│  Qlik Sense     │<──────────────────────────────────────┘
│   (Embedded)    │
│                 │   5. Validate Token & Load Dashboard
│  qlik.hsbc.com  │
│                 │
└─────────────────┘
         │
         │ 6. Render Dashboard in Iframe
         ▼
┌─────────────────┐
│  User sees      │
│  Dashboard      │
└─────────────────┘
```

#### Component 1: SSO Token Generation (JWT)

**Purpose:** Generate secure JWT token for Qlik authentication

**JWT Token Structure:**
```json
{
  "header": {
    "alg": "HS256",
    "typ": "JWT"
  },
  "payload": {
    "sub": "sarah.chen@hsbc.com",
    "name": "Sarah Chen",
    "email": "sarah.chen@hsbc.com",
    "groups": ["Portfolio Directors", "APAC Equities Team"],
    "clientId": "CLIENT-12345",
    "mandateId": "MANDATE-67890",
    "dateFrom": "2025-01-01",
    "dateTo": "2025-09-30",
    "iat": 1729600000,
    "exp": 1729603600
  },
  "signature": "HMACSHA256(...)"
}
```

**Token Generation Process (Portal Backend):**

```typescript
// Pseudo-code for JWT token generation
import jwt from 'jsonwebtoken';

function generateQlikJWT(user, context) {
  const secret = getSecretFromSecretManager('qlik-jwt-signing-secret');

  const payload = {
    sub: user.email,
    name: user.name,
    email: user.email,
    groups: user.roles, // e.g., ["Portfolio Directors", "APAC Equities Team"]
    clientId: context.clientId,
    mandateId: context.mandateId,
    dateFrom: context.dateFrom || '2025-01-01',
    dateTo: context.dateTo || new Date().toISOString().split('T')[0],
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 3600 // 1 hour expiry
  };

  const token = jwt.sign(payload, secret, { algorithm: 'HS256' });
  return token;
}
```

**Alternative: Qlik Ticket Authentication**

If JWT not supported by Qlik environment, use Qlik Ticket authentication:

```typescript
// Pseudo-code for Qlik Ticket generation
import axios from 'axios';

async function generateQlikTicket(user, context) {
  const qlikAuthUrl = 'https://qlik.hsbc.com/qps/ticket';
  const qlikServiceAccount = {
    username: 'portal-service',
    password: getSecretFromSecretManager('qlik-service-password')
  };

  const response = await axios.post(qlikAuthUrl, {
    UserDirectory: 'HSBC',
    UserId: user.email,
    Attributes: [
      { Name: 'clientId', Value: context.clientId },
      { Name: 'mandateId', Value: context.mandateId }
    ]
  }, {
    headers: {
      'X-Qlik-Xrfkey': generateXrfKey(),
      'Content-Type': 'application/json'
    },
    httpsAgent: new https.Agent({
      cert: qlikServiceAccount.cert,
      key: qlikServiceAccount.key
    })
  });

  return response.data.Ticket;
}
```

#### Component 2: Iframe URL Construction

**Purpose:** Construct Qlik dashboard URL with SSO token and context parameters

**URL Format:**
```
https://qlik.hsbc.com/sense/single/?appid={APP_ID}&sheet={SHEET_ID}&opt=currsel&qlikTicket={TOKEN}&clientId={CLIENT_ID}&mandateId={MANDATE_ID}
```

**Parameters:**
- `appid`: Qlik App ID (e.g., "abc123-def456-ghi789")
- `sheet`: Qlik Sheet ID (e.g., "CJqpBp" - Qlik-generated ID)
- `opt=currsel`: Option to display only current sheet (no sheet list)
- `qlikTicket`: JWT token or Qlik ticket for SSO authentication
- `clientId`, `mandateId`: Context parameters for automatic filtering

**Frontend Code:**
```typescript
// React component for embedded Qlik dashboard
import React, { useState, useEffect } from 'react';

interface QlikDashboardProps {
  dashboardId: string; // Portal dashboard catalog ID
  context: {
    clientId?: string;
    mandateId?: string;
    dateFrom?: string;
    dateTo?: string;
  };
}

function QlikDashboard({ dashboardId, context }: QlikDashboardProps) {
  const [iframeUrl, setIframeUrl] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadDashboard() {
      try {
        // Call portal backend API to generate SSO token and construct URL
        const response = await fetch(`/api/qlik/dashboard/${dashboardId}/url`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ context })
        });

        if (!response.ok) {
          throw new Error('Failed to load dashboard');
        }

        const data = await response.json();
        setIframeUrl(data.iframeUrl);
        setLoading(false);
      } catch (err) {
        setError(err.message);
        setLoading(false);
      }
    }

    loadDashboard();
  }, [dashboardId, context]);

  if (loading) {
    return <div>Loading dashboard...</div>;
  }

  if (error) {
    return (
      <div className="error">
        <p>⚠️ Dashboard loading failed: {error}</p>
        <button onClick={() => window.location.reload()}>Retry</button>
      </div>
    );
  }

  return (
    <div className="qlik-dashboard-container">
      <div className="dashboard-actions">
        <button onClick={() => openFullscreen()}>⛶ Fullscreen</button>
        <button onClick={() => openInQlik()}>🔗 Open in Qlik</button>
      </div>
      <iframe
        src={iframeUrl}
        width="100%"
        height="800px"
        frameBorder="0"
        style={{ border: 'none' }}
        allow="fullscreen"
        title={`Qlik Dashboard: ${dashboardId}`}
      />
    </div>
  );
}
```

#### Component 3: Qlik Configuration (QMC)

**Purpose:** Configure Qlik Sense to accept SSO tokens from portal

**Qlik Virtual Proxy Configuration:**

1. **Create Virtual Proxy** (in Qlik QMC)
   - Name: "Portal Integration"
   - Prefix: "/sense/single"
   - Session Cookie Header Name: "X-Qlik-Session-Portal"

2. **Configure JWT Authentication**
   - Authentication Method: JWT
   - JWT Attribute for User ID: "sub" (maps to user email)
   - JWT Attribute for User Directory: "HSBC" (hard-coded)
   - JWT Signing Secret: [Same secret used by portal for signing tokens]

3. **Configure Attribute Mapping**
   - Map JWT claims to Qlik attributes:
     - JWT "groups" → Qlik "groups"
     - JWT "clientId" → Qlik custom attribute "clientId"
     - JWT "mandateId" → Qlik custom attribute "mandateId"

4. **Configure Section Access (Row-Level Security)**
   - In Qlik app script, add Section Access:
     ```qlik
     Section Access;
     LOAD * INLINE [
       ACCESS, USERID, CLIENTID
       ADMIN, portal-service, *
       USER, sarah.chen@hsbc.com, *
       USER, michelle.lee@hsbc.com, *
       USER, john.smith@client.com, CLIENT-12345
     ];

     Section Application;
     // Main data model here
     ```
   - This enforces row-level security: Clients see only their own data

#### Component 4: Dashboard Catalog (Portal Database)

**Purpose:** Store metadata about available Qlik dashboards

**Database Schema:**
```sql
CREATE TABLE qlik_dashboards (
  id UUID PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  description TEXT,
  app_id VARCHAR(255) NOT NULL,
  sheet_id VARCHAR(255) NOT NULL,
  target_roles JSON NOT NULL, -- e.g., ["Portfolio Directors", "Clients"]
  context_params JSON, -- e.g., {"clientId": "{clientId}", "mandateId": "{mandateId}"}
  icon VARCHAR(50),
  status VARCHAR(20) NOT NULL DEFAULT 'active', -- active | inactive | deprecated
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_qlik_dashboards_status ON qlik_dashboards(status);
```

**Sample Data:**
```sql
INSERT INTO qlik_dashboards (name, description, app_id, sheet_id, target_roles, context_params, icon, status)
VALUES
  ('Performance Attribution', 'Analyze performance attribution by sector, security, and style',
   'abc123-def456', 'sheet-001', '["Portfolio Directors"]',
   '{"clientId": "{clientId}", "mandateId": "{mandateId}"}', '📊', 'active'),

  ('Risk Analytics', 'Value at Risk, tracking error, and risk attribution',
   'abc123-def456', 'sheet-002', '["Risk Managers", "Portfolio Directors"]',
   '{"clientId": "{clientId}", "mandateId": "{mandateId}"}', '📈', 'active'),

  ('Operational KPIs', 'Mandate pipeline, SLA compliance, onboarding metrics',
   'def456-ghi789', 'sheet-001', '["Operations Managers"]',
   '{}', '📋', 'active'),

  ('Client Performance', 'Simplified performance dashboard for clients',
   'ghi789-jkl012', 'sheet-001', '["Clients", "Client Relations"]',
   '{"clientId": "{clientId}"}', '📊', 'active');
```

#### Component 5: Usage Analytics (Portal Logs)

**Purpose:** Track dashboard usage for BI team analytics

**Logging Events:**
- Dashboard viewed (user, dashboard ID, timestamp)
- Dashboard load time (ms)
- SSO authentication success/failure
- Dashboard session duration (time spent)

**Database Schema:**
```sql
CREATE TABLE qlik_dashboard_usage (
  id UUID PRIMARY KEY,
  user_id UUID NOT NULL REFERENCES users(id),
  dashboard_id UUID NOT NULL REFERENCES qlik_dashboards(id),
  client_id VARCHAR(50),
  mandate_id VARCHAR(50),
  viewed_at TIMESTAMP DEFAULT NOW(),
  load_time_ms INTEGER,
  session_duration_seconds INTEGER,
  sso_success BOOLEAN,
  error_message TEXT
);

CREATE INDEX idx_qlik_usage_viewed_at ON qlik_dashboard_usage(viewed_at);
CREATE INDEX idx_qlik_usage_dashboard_id ON qlik_dashboard_usage(dashboard_id);
```

**Analytics Queries:**
```sql
-- Most viewed dashboards (last 30 days)
SELECT d.name, COUNT(*) AS view_count
FROM qlik_dashboard_usage u
JOIN qlik_dashboards d ON u.dashboard_id = d.id
WHERE u.viewed_at > NOW() - INTERVAL '30 days'
GROUP BY d.name
ORDER BY view_count DESC;

-- Average load time by dashboard
SELECT d.name, AVG(u.load_time_ms) AS avg_load_time_ms
FROM qlik_dashboard_usage u
JOIN qlik_dashboards d ON u.dashboard_id = d.id
WHERE u.viewed_at > NOW() - INTERVAL '30 days'
GROUP BY d.name
ORDER BY avg_load_time_ms DESC;

-- SSO success rate
SELECT
  COUNT(*) FILTER (WHERE sso_success = TRUE) AS success_count,
  COUNT(*) FILTER (WHERE sso_success = FALSE) AS failure_count,
  ROUND(100.0 * COUNT(*) FILTER (WHERE sso_success = TRUE) / COUNT(*), 2) AS success_rate_percent
FROM qlik_dashboard_usage
WHERE viewed_at > NOW() - INTERVAL '7 days';
```

---

## Data Requirements

### Qlik Dashboard Metadata (Cached in Portal)

Portal caches metadata about available dashboards for fast display.

| Data Field | Data Type | Update Frequency | Retention | Source | Priority |
|------------|-----------|------------------|-----------|--------|----------|
| Dashboard ID | UUID | Once (creation) | Permanent | Portal Admin | Critical |
| Dashboard Name | String | On update | Permanent | Portal Admin | Critical |
| Description | Text | On update | Permanent | Portal Admin | High |
| Qlik App ID | String | On update | Permanent | Qlik QMC | Critical |
| Qlik Sheet ID | String | On update | Permanent | Qlik QMC | Critical |
| Target Roles | JSON Array | On update | Permanent | Portal Admin | High |
| Context Parameters | JSON Object | On update | Permanent | Portal Admin | High |
| Icon | String | On update | Permanent | Portal Admin | Low |
| Status | Enum | On update | Permanent | Portal Admin | High |

**Retention Policy:**
- **Active Dashboards:** Cached indefinitely
- **Inactive Dashboards:** Retained for 1 year (audit trail)
- **Usage Logs:** Retained for 3 years (compliance)

**Data Volume Estimates:**
- **Total Dashboards:** 20-30
- **Active Dashboards:** 15-20
- **Dashboard Views per Day:** 200-500
- **Unique Users per Day:** 50-100

---

## Non-Functional Requirements

### Performance Requirements

| Requirement | Target | Measurement |
|-------------|--------|-------------|
| **Dashboard Load Time** | < 5 seconds | Time from clicking dashboard to full render (including SSO token generation and Qlik load) |
| **SSO Token Generation** | < 500ms | Time for portal backend to generate JWT token |
| **Iframe Render Time** | < 3 seconds | Time for Qlik to validate token and render dashboard in iframe |
| **Dashboard Interaction Response** | < 1 second | Time for Qlik to respond to user interactions (click, filter, drill-down) |
| **Dashboard Auto-Refresh** | 15 minutes | Frequency of automatic data refresh in embedded dashboards |

### Reliability Requirements

| Requirement | Target | Measurement |
|-------------|--------|-------------|
| **Qlik API Availability** | > 99.0% | Qlik server uptime (HSBC IT responsibility) |
| **SSO Authentication Success Rate** | > 99.5% | Successful token validations / total attempts |
| **Portal Uptime** | > 99.9% | Portal iframe embedding functionality availability |
| **Dashboard Availability** | > 99.0% | Dashboards loadable and functional |

**Failure Handling:**

- **Qlik Server Down:** Portal displays error message in iframe area: "⚠️ Analytics dashboard temporarily unavailable. Last known status: Maintenance 2am-3am HKT."
- **SSO Token Expired:** Qlik prompts user to refresh page, portal generates new token
- **Invalid App/Sheet ID:** Portal displays error: "❌ Dashboard not found. Please contact BI team."
- **Network Timeout:** Portal displays timeout error after 30 seconds, offers "Retry" button

### Security Requirements

| Requirement | Implementation |
|-------------|----------------|
| **SSO Authentication** | JWT token with HMAC SHA-256 signature OR Qlik Ticket authentication |
| **Token Expiry** | JWT tokens expire after 1 hour (configurable) |
| **Secrets Management** | JWT signing secret stored in GCP Secret Manager (not in code or database) |
| **HTTPS Encryption** | TLS 1.3 for all portal ↔ Qlik communication |
| **Row-Level Security** | Qlik Section Access enforces data visibility based on user groups and client context |
| **Audit Logging** | All dashboard views logged with user, dashboard, timestamp, context |
| **IP Whitelisting** | Qlik only accepts requests from portal server IPs (optional, based on network architecture) |

**Data Privacy:**

- Dashboard data contains client PII (names, AUM, performance)
- Qlik enforces row-level security (clients see only their own data)
- Portal logs dashboard access for compliance audit trail
- GDPR/PDPA compliance for data retention

### Scalability Requirements

| Requirement | Target | Notes |
|-------------|--------|-------|
| **Concurrent Users** | 100 users | Portal users viewing Qlik dashboards simultaneously |
| **Dashboards Supported** | 50 dashboards | Portal can catalog and embed up to 50 Qlik dashboards |
| **Token Generation Throughput** | 1000 tokens/minute | Portal backend can generate JWT tokens for burst traffic |
| **Qlik Server Load** | Monitor | Qlik server capacity depends on Qlik licensing and hardware (HSBC IT responsibility) |

---

## Open Questions

### Critical (Required for MVP Planning)

#### 1. Qlik Licensing Model

**Question:** What is HSBC's Qlik licensing model: Named User licenses or Capacity-based (User Access or Token Access)?

**Context:** Licensing model affects integration approach and cost:
- **Named User:** Each user needs license → High cost, limited users
- **Capacity (User Access):** Unlimited users within capacity allocation → Lower cost, scales better
- **Capacity (Token Access):** Authenticated users via portal → May support embedded use case

**Impact:**
- If **Named User**: Embedding may still require user licenses → High cost
- If **Capacity (User Access)**: Embedding may be included → Lower cost, better for MVP
- If **Token Access**: Embedding explicitly supported → Ideal for portal integration

**Owner:** HSBC Procurement / BI Team / Qlik Account Manager
**Decision Needed By:** Week 1
**Recommendation:** Schedule call with Qlik Account Manager to confirm licensing model and whether embedded iframe use case is covered under existing agreement. If not, negotiate capacity-based licensing for portal.

---

#### 2. SSO Authentication Method

**Question:** Does HSBC's Qlik environment support JWT authentication, or must we use Qlik Ticket authentication?

**Context:** JWT is modern, stateless, easier to implement. Qlik Ticket is older method requiring API calls to Qlik QPS (Proxy Service).

**Impact:**
- If **JWT supported**: Recommended approach (simpler, more secure)
- If **JWT not supported**: Must use Ticket authentication (more complex, requires Qlik QPS API access and certificates)

**Owner:** HSBC BI Team / Qlik Administrator
**Decision Needed By:** Week 1
**Recommendation:** Check Qlik Sense version (JWT requires Qlik Sense Enterprise April 2020 or later). If older version, confirm Ticket authentication process and obtain QPS API credentials.

---

#### 3. Qlik Virtual Proxy Configuration

**Question:** Does HSBC have a dedicated Qlik Virtual Proxy for portal integration, or must we use default proxy?

**Context:** Virtual proxy allows custom authentication configuration, URL prefix, and session management without affecting other Qlik users.

**Impact:**
- If **Dedicated proxy available**: Can configure portal-specific settings (e.g., `/sense/portal` prefix, custom session timeout)
- If **Shared default proxy**: Must coordinate configuration changes with BI team (affects all Qlik users)

**Owner:** HSBC BI Team / Qlik Administrator
**Decision Needed By:** Week 2
**Recommendation:** Create dedicated virtual proxy for portal integration to isolate configuration and prevent conflicts with other Qlik access methods (e.g., native Qlik web client, Qlik mobile app).

---

#### 4. Qlik App and Sheet IDs

**Question:** What are the Qlik App IDs and Sheet IDs for the dashboards to be embedded in portal MVP?

**Context:** Portal needs exact App IDs and Sheet IDs to construct iframe URLs. These are GUID-style identifiers generated by Qlik.

**Impact:** Cannot complete MVP without App/Sheet IDs.

**Owner:** HSBC BI Team
**Decision Needed By:** Week 2
**Recommendation:** BI team to provide spreadsheet with:
- Dashboard Name
- Qlik App ID (e.g., "abc123-def456-ghi789")
- Sheet ID (e.g., "CJqpBp")
- Description
- Target Users

---

#### 5. Row-Level Security Implementation

**Question:** Are Qlik apps already configured with Section Access for row-level security, or must this be implemented for portal integration?

**Context:** Clients must only see their own data. Qlik Section Access enforces this based on user attributes (e.g., clientId).

**Impact:**
- If **Already configured**: Portal can leverage existing security → Fast MVP
- If **Not configured**: BI team must implement Section Access in each app → Delays MVP

**Owner:** HSBC BI Team
**Decision Needed By:** Week 2
**Recommendation:** Review existing Qlik apps to determine if Section Access is already configured. If not, prioritize implementation for client-facing dashboards (Client Performance) before MVP.

---

### Important (Required for Detailed Design)

#### 6. Context Parameter Handling in Qlik

**Question:** How should context parameters (clientId, mandateId) be used in Qlik dashboards? Via variables, set analysis, or selections?

**Context:** Portal passes context via URL parameters (e.g., `?clientId=CLIENT-12345`). Qlik must use these to filter data automatically.

**Impact:** Affects Qlik dashboard design (how to consume URL parameters).

**Owner:** HSBC BI Team
**Decision Needed By:** Month 1
**Recommendation:** Use Qlik variable definitions in load script to capture URL parameters, then use in set analysis expressions for automatic filtering. Example:
```qlik
// In load script
SET vClientId = if(len('$(vClientId_URL)') > 0, '$(vClientId_URL)', '*');

// In chart expression
Sum({<ClientID = {'$(vClientId)'}>} AUM)
```

---

#### 7. Dashboard Refresh Frequency

**Question:** How frequently should embedded dashboards auto-refresh data? Real-time, hourly, daily?

**Context:** Qlik dashboards can auto-refresh on a schedule. Frequent refresh may impact Qlik server load.

**Impact:** Affects user experience (data freshness) and Qlik server capacity.

**Owner:** HSBC BI Team / IT Infrastructure
**Decision Needed By:** Month 1
**Recommendation:** Configure auto-refresh based on data source update frequency:
- **Performance data:** Daily (refreshes overnight with Clearwater ETL)
- **Operational KPIs:** Hourly (near real-time for SLA monitoring)
- **Client Performance:** Daily

---

#### 8. Mobile Responsiveness

**Question:** Are Qlik dashboards designed with responsive layouts for mobile viewing?

**Context:** Portal users (especially Client Relations) may access dashboards on mobile. Qlik Sense has built-in responsive design, but effectiveness depends on dashboard complexity.

**Impact:** Affects mobile user experience.

**Owner:** HSBC BI Team
**Decision Needed By:** Month 1
**Recommendation:** Review existing dashboards on mobile devices (tablet/phone). Simplify layouts for mobile or create mobile-specific sheet versions if needed.

---

#### 9. Dashboard Export and Sharing

**Question:** Should embedded dashboards support export to PDF/Excel and email sharing?

**Context:** Users may want to export dashboard snapshots for offline review or client sharing.

**Impact:** Affects feature scope and Qlik configuration.

**Owner:** HSBC Product Team / BI Team
**Decision Needed By:** Month 1
**Recommendation:** Enable export functionality in Qlik dashboards (configure in sheet properties). Portal can provide "Export" button that triggers Qlik export API or in-dashboard export button.

---

#### 10. Fullscreen Mode

**Question:** Should embedded dashboards support fullscreen mode (expand iframe to cover entire browser window)?

**Context:** Users may want larger view of dashboards for detailed analysis.

**Impact:** Affects portal UI design (fullscreen button placement).

**Owner:** HSBC UX Team
**Decision Needed By:** Month 1
**Recommendation:** Implement fullscreen button above iframe. Use HTML5 Fullscreen API to expand iframe. Provide ESC key or close button to exit fullscreen.

---

#### 11. Error Handling and Retry

**Question:** How should portal handle Qlik loading errors (timeout, auth failure)? Automatic retry or manual retry only?

**Context:** Network issues or Qlik server outages may cause dashboard loading failures.

**Impact:** Affects error handling logic and user experience.

**Owner:** HSBC IT Architecture Team
**Decision Needed By:** Month 1
**Recommendation:** Display user-friendly error message with "Retry" button. Do not auto-retry (may cause infinite loops). Log errors for IT Support investigation.

---

### Nice to Have (Can Be Deferred)

#### 12. Custom Charts Post-MVP

**Question:** Which dashboards should be migrated from iframe embedding to custom charts post-MVP?

**Context:** Hybrid approach (Option 3) allows migrating high-value dashboards to custom charts for better UX.

**Impact:** Affects post-MVP roadmap and development effort.

**Owner:** HSBC Product Team / BI Team
**Decision Needed By:** Month 3 (post-MVP)
**Recommendation:** Defer decision to Month 3 post-MVP. Evaluate based on:
- Dashboard complexity (simple KPIs are candidates for custom charts)
- Usage frequency (homepage KPIs benefit from custom integration)
- Mobile usage patterns
- User feedback on embedded iframe UX

---

#### 13. Qlik Mashup API

**Question:** Should portal use Qlik Mashup API (Capability APIs) for advanced integration (custom selections, bookmark sharing)?

**Context:** Qlik Capability APIs allow JavaScript to control embedded Qlik content programmatically (e.g., apply selections from portal UI).

**Impact:** Affects post-MVP roadmap and integration depth.

**Owner:** HSBC BI Team / Dev Team
**Decision Needed By:** Month 3 (post-MVP)
**Recommendation:** Defer to post-MVP. MVP uses simple iframe embedding. Post-MVP can explore Capability APIs for advanced features (e.g., portal filter controls that apply Qlik selections).

---

#### 14. Dashboard Bookmarks

**Question:** Should portal support saving and sharing Qlik bookmarks (saved dashboard states)?

**Context:** Qlik bookmarks allow users to save dashboard selections and filters for later recall or sharing.

**Impact:** Affects post-MVP feature roadmap.

**Owner:** HSBC Product Team
**Decision Needed By:** Month 3 (post-MVP)
**Recommendation:** Defer to post-MVP Phase 2. MVP uses URL parameters for context filtering (simpler than bookmarks).

---

#### 15. Dashboard Storytelling

**Question:** Should portal support Qlik Storytelling feature (narrated data presentations)?

**Context:** Qlik Storytelling allows creating slide-based presentations of dashboard insights.

**Impact:** Affects post-MVP feature roadmap.

**Owner:** HSBC BI Team / Product Team
**Decision Needed By:** Month 3 (post-MVP)
**Recommendation:** Defer to post-MVP Phase 3. MVP focuses on dashboard viewing only. Storytelling is advanced feature for power users.

---

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| **Qlik licensing insufficient** | Medium | High | Confirm licensing model in Week 1. Negotiate capacity-based licensing if needed. Fallback: Limit dashboard access to subset of users (Portfolio Directors only). |
| **SSO configuration complex** | Medium | Medium | Engage Qlik Administrator early (Week 1). Allocate 1-2 weeks for SSO testing. Use Qlik Ticket authentication as fallback if JWT not supported. |
| **Dashboard performance slow** | Medium | Medium | Test dashboard load times with realistic data volumes. Optimize Qlik app performance (reduce data model size, use aggregations). Consider caching strategies. |
| **Row-level security gaps** | High | High | Thoroughly test Section Access configuration. Conduct security audit before MVP go-live. Ensure clients cannot see other clients' data. |
| **Mobile UX poor** | Medium | Low | Test dashboards on mobile devices early. Simplify dashboard layouts or create mobile-specific sheets. Set user expectations (some dashboards desktop-only). |
| **Iframe embedding restrictions** | Low | High | Some browsers block third-party cookies in iframes (Safari, Firefox). Test across browsers. Configure Qlik CORS settings. Use SameSite cookie attributes. |
| **Dashboard catalog outdated** | Medium | Low | Implement process for BI team to notify portal team when dashboards change (App ID, Sheet ID). Automate catalog updates via API if possible. |
| **Context parameter mismatch** | Medium | Medium | Validate context parameters in portal before passing to Qlik. Document parameter naming conventions. Test dashboard filtering with various contexts. |
| **User adoption resistance** | Medium | Medium | Conduct user training sessions before go-live. Provide "Open in Qlik" fallback for users preferring native Qlik interface. Gather feedback and iterate. |
| **Qlik server capacity** | Low | High | Monitor Qlik server CPU/memory during portal rollout. Coordinate with IT Infrastructure to add capacity if needed. Implement dashboard usage analytics to track load. |

---

## Dependencies

| Dependency | Description | Owner | Status | Deadline |
|------------|-------------|-------|--------|----------|
| **Qlik Licensing Confirmation** | Confirm capacity-based licensing covers portal embedding | Procurement / Qlik AM | Pending | Week 1 |
| **SSO Configuration** | Configure JWT or Ticket authentication in Qlik | BI Team / Qlik Admin | Pending | Week 2 |
| **Virtual Proxy Setup** | Create dedicated virtual proxy for portal integration | BI Team / Qlik Admin | Pending | Week 2 |
| **Dashboard App/Sheet IDs** | Provide IDs for dashboards to embed in MVP | BI Team | Pending | Week 2 |
| **Row-Level Security** | Implement Section Access in Qlik apps | BI Team | Pending | Month 1 |
| **Context Parameter Handling** | Design how Qlik consumes URL parameters for filtering | BI Team | Pending | Month 1 |
| **Dashboard Responsive Design** | Ensure dashboards work on mobile devices | BI Team | Pending | Month 1 |
| **GCP Secret Manager** | Store JWT signing secret securely | IT Infrastructure | Pending | Week 2 |
| **Portal Admin Interface** | Dashboard catalog management UI | Dev Team | Pending | Month 1 |
| **Monitoring and Logging** | Dashboard usage analytics and error logging | Dev Team | Pending | Month 2 |

---

## Success Criteria

### MVP Success Criteria (Q4 2025)

**Functional Success:**
- [ ] Portal embeds 5 key Qlik dashboards via iframe (Performance Attribution, Risk Analytics, Portfolio Analytics, Operational KPIs, Client Performance)
- [ ] SSO authentication works seamlessly (no separate Qlik login required)
- [ ] Context parameters passed correctly (dashboards pre-filtered by client ID, mandate ID)
- [ ] Row-level security enforced (clients see only their own data)
- [ ] Dashboard catalog allows BI team to add/edit/remove dashboards
- [ ] Fullscreen mode expands dashboards to full browser window
- [ ] "Open in Qlik" link provides access to native Qlik interface for power users
- [ ] Mobile responsive iframe sizing works on tablet/phone

**Performance Success:**
- [ ] Dashboard load time < 5 seconds (95% of requests)
- [ ] SSO token generation < 500ms (99% of requests)
- [ ] Dashboard interactions responsive < 1 second (drill-down, filter)

**Reliability Success:**
- [ ] SSO authentication success rate > 99.5%
- [ ] Portal uptime > 99.9%
- [ ] Dashboard availability > 99.0% (depends on Qlik server)

**User Adoption Success:**
- [ ] 60% of Portfolio Directors access dashboards via portal (vs logging into Qlik directly)
- [ ] 40% of clients (external users) access Client Performance dashboard at least once per quarter
- [ ] Dashboard usage (views) increases 20% vs standalone Qlik (due to easier access)
- [ ] User satisfaction score > 4.0/5.0 in post-launch survey

**Cost Savings:**
- [ ] Reduce Qlik named user licenses by 20-30% (if capacity-based licensing adopted)
- [ ] ROI: License savings cover integration development cost within 12-18 months

### Post-MVP Success Criteria (H1 2026)

**Enhanced Features:**
- [ ] Custom charts for high-value KPIs (homepage KPI cards built with Qlik APIs)
- [ ] Advanced interactions using Qlik Capability APIs (portal filter controls apply Qlik selections)
- [ ] Dashboard bookmarks allow saving and sharing dashboard states
- [ ] Scheduled dashboard reports (email PDF weekly/monthly)
- [ ] Qlik Storytelling integration for narrated data presentations

**Integration Depth:**
- [ ] Qlik dashboard data combined with Clearwater data in portal UI (mashup charts)
- [ ] Cross-system navigation (click Qlik chart → navigate to related portal page)
- [ ] Portal-managed dashboard collections (group dashboards by topic)

---

## Next Steps

### Immediate Actions (Week 1)

1. **Schedule Qlik Discovery Call**
   - **Owner:** Wilson TAI
   - **Participants:** HSBC BI Team, Qlik Administrator, Qlik Account Manager, Project Team
   - **Objective:** Confirm licensing model, SSO method, virtual proxy availability
   - **Deliverable:** Licensing confirmed, SSO approach agreed, virtual proxy setup planned

2. **Request Dashboard Inventory**
   - **Owner:** HSBC BI Team
   - **Objective:** Provide list of existing Qlik dashboards with App IDs, Sheet IDs, descriptions, target users
   - **Deliverable:** Spreadsheet with dashboard metadata for portal catalog

3. **Test SSO Authentication**
   - **Owner:** HSBC BI Team / Qlik Administrator
   - **Objective:** Generate test JWT token, verify Qlik can validate and grant session
   - **Deliverable:** Successful SSO test, documentation of configuration steps

### Month 1 Actions

4. **Configure Virtual Proxy**
   - **Owner:** HSBC BI Team / Qlik Administrator
   - **Deliverable:** Dedicated virtual proxy for portal integration with JWT authentication configured

5. **Implement Row-Level Security**
   - **Owner:** HSBC BI Team
   - **Deliverable:** Section Access configured in priority Qlik apps (Performance Attribution, Client Performance)

6. **Design Portal Dashboard Catalog UI**
   - **Owner:** UX Designer
   - **Deliverable:** Figma mockups for analytics page, dashboard list, embedded iframe, admin configuration

7. **Develop SSO Token Generation**
   - **Owner:** Backend Developer
   - **Deliverable:** Portal API endpoint generates JWT tokens, stores signing secret in Secret Manager

8. **Develop Iframe Embedding**
   - **Owner:** Frontend Developer
   - **Deliverable:** React component embeds Qlik dashboard with SSO token, handles errors

### Month 2 Actions (Testing & Launch)

9. **Integration Testing**
   - **Owner:** QA Team
   - **Deliverable:** Test scenarios covering SSO, context parameters, row-level security, mobile responsiveness

10. **User Acceptance Testing (UAT)**
    - **Owner:** HSBC Portfolio Directors, Operations Managers, BI Team
    - **Deliverable:** UAT sign-off with no critical issues

11. **Production Deployment**
    - **Owner:** DevOps Team
    - **Deliverable:** Portal deployed to production with Qlik integration live

12. **User Training**
    - **Owner:** Training Team
    - **Deliverable:** Training sessions conducted, user guides published

### Month 3 Actions (Post-Launch)

13. **Monitor Usage Analytics**
    - **Owner:** BI Team / Product Team
    - **Deliverable:** Dashboard usage reports (view counts, load times, SSO success rates)

14. **Gather User Feedback**
    - **Owner:** Product Team
    - **Deliverable:** User survey results, feedback analysis, improvement backlog

15. **Evaluate Custom Chart Migration**
    - **Owner:** Product Team / BI Team
    - **Deliverable:** Decision on which dashboards to migrate to custom charts post-MVP (Phase 2)

---

**END OF DOCUMENT**

**Document Status:** Draft v1.0 - Ready for stakeholder review

**Next Review:** Upon confirmation of Qlik licensing model and SSO authentication method

**Sign-Off Required From:**
- Wilson C W TAI (Lead Solution Architect)
- HSBC BI Team Lead
- HSBC Qlik Administrator
- HSBC Portfolio Director (Sarah Chen)
- HSBC Operations Manager (David Wong)
