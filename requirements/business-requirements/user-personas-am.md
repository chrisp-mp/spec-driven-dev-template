---
# Document Metadata
title: "User Personas: HSBC Asset Management Internal Staff"
status: draft
version: 1.0
author: Jason Morrissey
created: 2025-10-23
last_updated: 2025-10-23
reviewers:
  - Edgar Gehringer
  - Marvis H Y Lau
  - Amalia (Client Services)
  - Joe (Wholesale Team)
related_docs:
  - requirements/business-requirements/client-portal-mvp.md
  - requirements/business-requirements/user-personas-life.md
  - requirements/business-requirements/user-personas-wpb.md

# Validation Status
validation:
  interviews_completed: false
  workshops_completed: false
  surveys_completed: false
  target_validation_date: 2025-11-30
  notes: "Preliminary personas based on BRD. Require validation through user interviews and workshops."
---

# User Personas: HSBC Asset Management Internal Staff

**Document Purpose:** This document defines detailed user personas for internal HSBC Asset Management staff who will use the Client Portal. These personas guide feature prioritization, UX design, and requirement validation.

**Status:** Draft - Pending User Validation
**Validation Required:** User interviews, workflow observations, and persona validation workshops scheduled for Month 1

---

## Table of Contents

1. [Persona Overview](#persona-overview)
2. [Persona 1: Portfolio Director / Head of Investments](#persona-1-portfolio-director--head-of-investments)
3. [Persona 2: Operations Manager / Compliance Officer](#persona-2-operations-manager--compliance-officer)
4. [Persona 3: Client Relations Manager / Institutional Sales](#persona-3-client-relations-manager--institutional-sales)
5. [Persona 4: Quantitative Analyst / Research Analyst](#persona-4-quantitative-analyst--research-analyst)
6. [Persona 5: CFO / Finance Director / Budget Controller](#persona-5-cfo--finance-director--budget-controller)
7. [Usage Patterns Summary](#usage-patterns-summary)
8. [Validation Plan](#validation-plan)

---

## Persona Overview

### Persona Summary Table

| Persona | Primary Role | Portal Usage | Technical Level | Key Portal Needs | Pain Points |
|---------|-------------|--------------|-----------------|------------------|-------------|
| Portfolio Director | Strategic oversight, performance monitoring | Daily - dashboards & reports | Medium | Real-time KPIs, benchmark analysis, executive reports | Data delays, reconciliation issues |
| Operations Manager | Process management, compliance | Daily - workflows & audit | Medium | Audit trails, SLA monitoring, compliance dashboards | Data silos, manual reconciliation |
| Client Relations | Client service, reporting | Multiple times daily | Medium | Fast report generation, document access, client updates | Report delays, ad-hoc requests |
| Quant Analyst | Data analysis, modeling | Daily - data access | High | Data exports, APIs, flexible dashboards | Data quality, access limitations |
| Finance Director | Financial oversight, billing | Weekly/Monthly | Medium | Fee breakdowns, billing reports, forecasts | Hidden costs, delayed reporting |

### User Distribution (Estimated)

- **Total Internal AM Users:** ~100-200 users
- Portfolio Directors/Heads: ~10-15 users
- Operations Managers/Compliance: ~20-30 users
- Client Relations/Sales: ~40-60 users
- Analysts (Quant/Research/Data): ~20-30 users
- Finance/Budget Controllers: ~10-15 users

---

## Persona 1: Portfolio Director / Head of Investments

### Profile Card

| Attribute | Details |
|-----------|---------|
| **Persona Name** | Sarah Chen |
| **Age Range** | 45-55 |
| **Job Title** | Head of Investments, APAC Equities |
| **Department** | Investment Management |
| **Years of Experience** | 20+ years in asset management |
| **Education** | MBA, CFA Charter holder |
| **Location** | Hong Kong office |

### Background & Context

**Professional Experience:**
- 20+ years in asset management with progressive leadership roles
- Deep expertise in portfolio construction, risk management, and client relationships
- Manages team of 15-20 portfolio managers and analysts
- Responsible for $10B+ AUM across multiple institutional mandates
- Reports directly to CIO and regional head

**Technical Proficiency:**
- Comfortable with business applications (Bloomberg, FactSet, MS Office)
- Uses dashboards and reporting tools regularly
- Prefers intuitive interfaces over complex systems
- Not a power user but expects professional-grade tools
- Relies on analysts for deep data extraction and modeling

**Work Environment:**
- Split time between desk work (60%) and client meetings (40%)
- Frequent travel to client sites across APAC region
- High-pressure environment with market-driven urgency
- Needs mobile access during commute and travel
- Works extended hours during market volatility

### Goals & Motivations

**Primary Goals:**
1. **Maximize Portfolio Performance** - Achieve consistent outperformance vs. benchmarks while managing risk within client mandates
2. **Maintain Client Satisfaction** - Ensure institutional clients receive superior service, timely reporting, and transparent communication
3. **Strategic Decision Making** - Make informed investment decisions based on real-time data and comprehensive analysis
4. **Team Leadership** - Enable team to focus on value-add activities rather than manual processes
5. **Risk Management** - Identify and mitigate portfolio risks proactively before they impact performance

**Success Metrics:**
- Portfolio alpha generation vs. benchmark
- Client retention rate and NPS scores
- Team productivity and morale
- Risk-adjusted returns (Sharpe ratio, information ratio)

**Motivations:**
- Professional reputation built on consistent performance
- Client trust and long-term relationships
- Competitive drive to outperform peers
- Desire for efficient tools that save time for strategic thinking

### Needs & Requirements

**Portal Feature Needs:**

1. **Real-Time Performance Dashboards**
   - Priority: Critical
   - Current YTD, QTD, MTD returns across all mandates
   - Performance attribution showing return drivers
   - Risk metrics (VaR, tracking error, volatility, max drawdown)
   - Benchmark comparisons with multiple benchmarks
   - Ability to drill down from portfolio to position level

2. **Executive Reporting**
   - Priority: Critical
   - One-click export to PowerPoint for board presentations
   - HSBC-branded templates for client reports
   - Customizable views for different audiences (clients, board, team)
   - Historical performance comparisons and trend analysis

3. **Risk Views**
   - Priority: High
   - Portfolio-level and position-level risk analytics
   - Factor exposure analysis
   - Stress testing and scenario analysis
   - Concentration risk monitoring

4. **Secure Access Controls**
   - Priority: Critical
   - View across all managed mandates
   - Granular permissions for team members
   - Audit trail of data access for compliance

5. **Mobile Responsiveness**
   - Priority: Medium
   - Tablet-optimized dashboards for client meetings
   - Quick access during commute and travel
   - Offline capability for presentations

**Data Requirements:**
- Real-time portfolio positions and valuations
- Daily performance calculations by 6:00 AM HKT
- Historical returns with 5+ years of history
- Benchmark data aligned with mandate specifications
- Risk analytics updated daily

**Integration Needs:**
- Clearwater for performance and risk data
- Qlik Sense for interactive analytics
- FactSet for market data context (future)

### Pain Points & Frustrations

**Current Challenges:**

1. **Data Delays**
   - **Impact:** High
   - **Description:** Performance data not available until late morning, preventing timely market response and client communication
   - **Quote:** *"I need to see yesterday's performance before the market opens, not after lunch. By then, the opportunity is gone."*

2. **Lack of Transparency**
   - **Impact:** High
   - **Description:** Conflicting data from different systems creates confusion and erodes confidence in reporting
   - **Quote:** *"I shouldn't need to call three different people to reconcile the same portfolio's return. There should be one source of truth."*

3. **Difficulty Reconciling Data**
   - **Impact:** Medium
   - **Description:** Manual effort required to match data across risk systems, performance systems, and client reports
   - **Quote:** *"I waste hours each month reconciling numbers that should already match. That's time I could spend on actual portfolio management."*

4. **Slow Report Generation**
   - **Impact:** High
   - **Description:** Cannot quickly prepare materials for unexpected client calls or urgent board requests
   - **Quote:** *"When a client calls with a question, I can't tell them I'll get back to them tomorrow. They expect answers immediately."*

5. **Limited Mobile Access**
   - **Impact:** Medium
   - **Description:** Cannot access portfolio data effectively during client meetings or travel
   - **Quote:** *"I'm embarrassed when I can't pull up basic portfolio information on my iPad during a client meeting. It makes us look behind the times."*

### User Journey: Morning Portfolio Review

**Typical Daily Workflow:**

```
6:30 AM - Arrive at office
         ↓
6:35 AM - Log into portal on desktop
         ↓
6:40 AM - Review KPI dashboard showing all mandates
         - Check overnight market moves
         - Identify portfolios with significant changes
         ↓
6:50 AM - Drill down into underperforming mandate
         - Review attribution analysis
         - Check position-level contributions
         - Assess risk metrics
         ↓
7:00 AM - Export summary to PowerPoint
         - Prepare for 7:30 AM team standup
         ↓
7:15 AM - Flag issues for analyst research
         - Email team with action items
         ↓
7:30 AM - Team meeting with portfolio insights
```

**Portal Touch Points:**
- **Duration:** 30-45 minutes
- **Frequency:** Daily
- **Key Actions:** Dashboard review, drill-down analysis, export, communication
- **Success Criteria:** Complete morning review before 7:30 AM team meeting

### Portal Feature Priorities

| Feature | Priority | Rationale | Usage Frequency |
|---------|----------|-----------|-----------------|
| KPI Management Dashboard | Must Have | Core daily workflow for performance monitoring | Daily |
| Performance Attribution | Must Have | Essential for understanding return drivers | Daily |
| Benchmark Comparison | Must Have | Client mandate compliance requirement | Daily |
| Export to PowerPoint | Must Have | Board and client presentation needs | 2-3x/week |
| Risk Analytics | Must Have | Portfolio risk management requirement | Daily |
| Historical Performance | Should Have | Context for current performance | Weekly |
| Custom Report Builder | Should Have | Ad-hoc client requests | Weekly |
| Mobile/Tablet Access | Nice to Have | Convenience during meetings and travel | As needed |

### Persona Quotes

> **On Performance Visibility:**
> *"I need to see the full picture of our portfolio performance in real-time, not wait days for reports that may already be outdated. When a client calls, I should have all the answers at my fingertips."*

> **On Data Quality:**
> *"One source of truth - that's all I'm asking for. No more spending hours reconciling the same numbers across three different systems."*

> **On Efficiency:**
> *"Every hour my team spends pulling data manually is an hour they're not spending on research and analysis. We need tools that work for us, not against us."*

> **On Client Service:**
> *"Our clients judge us not just on returns, but on responsiveness. If I can't answer a simple question immediately, they wonder what else we can't do."*

---

## Persona 2: Operations Manager / Compliance Officer

### Profile Card

| Attribute | Details |
|-----------|---------|
| **Persona Name** | David Wong |
| **Age Range** | 38-48 |
| **Job Title** | Senior Operations Manager / Head of Compliance |
| **Department** | Operations & Compliance |
| **Years of Experience** | 12-18 years in operations/compliance |
| **Education** | Bachelor's in Business/Finance, CPA or compliance certification |
| **Location** | Hong Kong office |

### Background & Context

**Professional Experience:**
- 15+ years in asset management operations and compliance
- Deep knowledge of regulatory requirements (HKMA, MAS, GDPR)
- Manages operational processes for onboarding, reporting, and data management
- Leads team of 10-15 operations and compliance specialists
- Interface between business units, IT, and external auditors

**Technical Proficiency:**
- Strong user of operational systems (workflow tools, document management)
- Comfortable with audit and compliance software
- Proficient in Excel for data analysis and reconciliation
- Process-focused with attention to detail
- Moderate technical skills but quick learner

**Work Environment:**
- Primarily desk-based with structured daily routines
- Manages multiple concurrent workflows and deadlines
- High interaction with business units, IT, and external stakeholders
- Pressure points around regulatory deadlines, audits, and client onboarding
- Requires reliable systems with strong audit trails

### Goals & Motivations

**Primary Goals:**
1. **Ensure Operational Excellence** - Maintain smooth, efficient operations with minimal errors and delays
2. **Regulatory Compliance** - Ensure all processes meet regulatory requirements and pass audits without findings
3. **Risk Mitigation** - Identify and eliminate operational risks before they cause business impact
4. **Process Improvement** - Continuously optimize workflows to improve efficiency and reduce manual effort
5. **Team Enablement** - Provide team with tools and processes to work efficiently and avoid burnout

**Success Metrics:**
- Zero regulatory findings in audits
- SLA compliance rates (onboarding, reporting, etc.)
- Operational error rates and remediation time
- Process efficiency metrics (cycle time, manual effort)
- Team satisfaction and retention

**Motivations:**
- Professional pride in error-free operations
- Avoiding regulatory penalties and reputational risk
- Recognition for process improvements and efficiency gains
- Creating sustainable workloads for team (avoiding burnout)

### Needs & Requirements

**Portal Feature Needs:**

1. **Comprehensive Audit Trails**
   - Priority: Critical
   - Complete logging of all user actions (who, what, when, where)
   - Immutable audit logs with tamper-proof storage
   - Easy export for auditor review
   - 7-year retention per regulatory requirements

2. **Compliance Dashboards**
   - Priority: Critical
   - Real-time view of compliance status across all mandates
   - Alerts for missing documentation or approaching deadlines
   - Regulatory reporting status and gaps
   - Access control reviews and certifications

3. **SLA Monitoring**
   - Priority: High
   - Real-time tracking of mandate onboarding progress
   - Automated alerts for tasks approaching or breaching SLAs
   - Bottleneck identification and escalation workflows
   - Historical SLA performance trends

4. **Document Management**
   - Priority: High
   - Centralized repository for all client documents (IMAs, KYC, etc.)
   - Version control with complete history
   - Document classification and metadata tagging
   - Retention policy enforcement

5. **Access Controls**
   - Priority: Critical
   - Role-based permissions aligned with job functions
   - Regular access reviews and recertification
   - Segregation of duties enforcement
   - User lifecycle management (provisioning, changes, de-provisioning)

**Data Requirements:**
- Complete audit logs for all portal activities
- Document metadata and version history
- Workflow status and task assignments
- User access records and changes
- Compliance checklist status

**Integration Needs:**
- Appian for workflow management
- Seismic for document management
- HSBC HR systems for user provisioning
- MS Dynamics for client records

### Pain Points & Frustrations

**Current Challenges:**

1. **Data Silos**
   - **Impact:** High
   - **Description:** Client data fragmented across multiple systems makes compliance monitoring difficult
   - **Quote:** *"We can't afford compliance failures. I need complete visibility into who accessed what data, when they accessed it, and what they did with it. Our audit trail must be bulletproof."*

2. **Manual Reconciliations**
   - **Impact:** High
   - **Description:** Time-consuming manual effort to reconcile data across systems, prone to human error
   - **Quote:** *"My team spends 20 hours a week just matching data between systems. That's half a person's job doing work a computer should do automatically."*

3. **Tool Integration Challenges**
   - **Impact:** Medium
   - **Description:** Different systems don't communicate, requiring manual data transfer and creating version control issues
   - **Quote:** *"We have six different systems for onboarding a single client. The handoffs are where things fall through the cracks."*

4. **Incomplete Audit Trails**
   - **Impact:** Critical
   - **Description:** Cannot prove who did what in current systems, creating audit risk
   - **Quote:** *"When auditors ask 'Who approved this?' I should be able to answer in 30 seconds with a complete audit trail. Right now, it takes days of detective work."*

5. **Alert Fatigue**
   - **Impact:** Medium
   - **Description:** Too many low-priority alerts make it hard to identify truly critical issues
   - **Quote:** *"I get 100 alerts a day. The critical ones get lost in the noise. I need intelligent alerting that knows what's urgent."*

### User Journey: Daily Compliance Review

**Typical Daily Workflow:**

```
8:00 AM - Log into portal
         ↓
8:05 AM - Review compliance dashboard
         - Check for new regulatory alerts
         - Review expiring client documents
         - Identify incomplete onboardings
         ↓
8:20 AM - Drill into flagged items
         - Review missing KYC documents
         - Check SLA status for late onboardings
         - Verify access control changes
         ↓
8:40 AM - Assign remediation tasks
         - Email team members with actions
         - Set follow-up reminders
         - Document compliance notes
         ↓
9:00 AM - Export reports for weekly compliance meeting
         ↓
9:15 AM - Review audit log for unusual activity
         - Investigate after-hours access
         - Verify privileged user actions
```

**Portal Touch Points:**
- **Duration:** 60-90 minutes
- **Frequency:** Daily
- **Key Actions:** Dashboard review, issue identification, task assignment, reporting
- **Success Criteria:** All critical compliance issues identified and assigned by 9:00 AM

### Portal Feature Priorities

| Feature | Priority | Rationale | Usage Frequency |
|---------|----------|-----------|-----------------|
| Audit Trail | Must Have | Regulatory requirement and audit defense | Daily |
| Compliance Dashboard | Must Have | Daily monitoring of compliance status | Daily |
| SLA Monitoring | Must Have | Operational performance and client commitments | Daily |
| Access Controls | Must Have | Security and segregation of duties | Daily |
| Document Management | Must Have | Regulatory documentation requirements | Daily |
| Automated Alerts | Should Have | Proactive issue identification | Daily |
| Downloadable Reports | Should Have | Audit preparation and management reporting | Weekly |
| Workflow Tracking | Should Have | Process efficiency and bottleneck identification | Daily |

### Persona Quotes

> **On Audit Trails:**
> *"We can't afford compliance failures. I need complete visibility into who accessed what data, when they accessed it, and what they did with it. Our audit trail must be bulletproof."*

> **On Data Integration:**
> *"Every system we add is another potential gap in our compliance coverage. We need one platform where everything connects seamlessly."*

> **On Efficiency:**
> *"My team is drowning in manual work. If we can automate reconciliations and reporting, they can focus on actually improving processes instead of just keeping the lights on."*

> **On Regulatory Pressure:**
> *"Regulators don't care that our systems are fragmented. They expect perfect documentation and complete audit trails. We need tools that make compliance the easy path, not the hard one."*

---

## Persona 3: Client Relations Manager / Institutional Sales

### Profile Card

| Attribute | Details |
|-----------|---------|
| **Persona Name** | Michelle Lee |
| **Age Range** | 32-42 |
| **Job Title** | Client Relations Manager / Senior Institutional Sales |
| **Department** | Client Services / Institutional Sales |
| **Years of Experience** | 8-15 years in client-facing roles |
| **Education** | Bachelor's degree, CFA or sales certifications |
| **Location** | Hong Kong office (with frequent client site visits) |

### Background & Context

**Professional Experience:**
- 10+ years in institutional client service and sales
- Manages relationships with 8-12 institutional clients ($500M-$2B each)
- Responsible for client satisfaction, retention, and growth
- Acts as primary interface between clients and internal teams
- Revenue responsibility for client base

**Technical Proficiency:**
- Strong user of client-facing tools (CRM, presentation software)
- Comfortable with reporting tools but not deeply technical
- Focuses on polish and professionalism in client deliverables
- Quick adopter of tools that improve client service
- Mobile-first mindset due to frequent travel

**Work Environment:**
- Split between office (40%), client meetings (40%), and travel (20%)
- High responsiveness expectations from clients (< 2 hour reply time)
- Frequent ad-hoc requests requiring quick turnaround
- Pressure to compete with other managers for client wallet share
- Works irregular hours to accommodate client time zones

### Goals & Motivations

**Primary Goals:**
1. **Client Satisfaction** - Maintain high NPS scores and strong client relationships
2. **Retention** - Prevent client attrition and mandate losses
3. **Growth** - Win additional mandates and increase wallet share
4. **Responsiveness** - Deliver fast, accurate responses to client requests
5. **Professional Image** - Present HSBC AM as sophisticated and technology-enabled

**Success Metrics:**
- Client retention rate (target: 95%+)
- NPS scores (target: > 50)
- Revenue growth from existing clients
- Response time to client requests
- Mandate win rate

**Motivations:**
- Commission and bonus tied to client satisfaction and growth
- Professional reputation in industry
- Competitive drive to outperform other relationship managers
- Pride in delivering exceptional client service

### Needs & Requirements

**Portal Feature Needs:**

1. **Fast Report Generation**
   - Priority: Critical
   - Ad-hoc report creation in under 5 minutes
   - HSBC-branded templates ready for client distribution
   - No dependency on operations team for standard requests
   - Multiple export formats (PDF, Excel, PowerPoint)

2. **Client Document Vault**
   - Priority: High
   - Centralized access to all client materials (contracts, reports, presentations)
   - Quick search and retrieval
   - Version control to avoid sending outdated materials
   - Secure sharing links for client distribution

3. **Real-Time Performance Updates**
   - Priority: High
   - Current portfolio status and returns
   - Ability to answer client questions on-the-spot
   - Mobile access during client meetings
   - Pre-market and post-market updates

4. **Professional Reporting**
   - Priority: Critical
   - HSBC-branded templates with professional design
   - Consistent formatting across all client deliverables
   - Customizable content for different client needs
   - Error-free calculations and data

5. **Communication Tools**
   - Priority: Medium
   - Notification when new reports available
   - Alert when client documents need renewal
   - Integration with email for client distribution

**Data Requirements:**
- Real-time portfolio performance for assigned clients only
- Client contact information and communication history
- Document repository with search capability
- Report generation history and templates

**Integration Needs:**
- Clearwater for performance data
- Seismic for document management
- MS Dynamics for client relationship data
- Qlik Sense for custom analytics

### Pain Points & Frustrations

**Current Challenges:**

1. **Ad-Hoc Reporting Demands**
   - **Impact:** Critical
   - **Description:** Clients expect customized reports within hours; current process takes days
   - **Quote:** *"When a client asks for a custom report, I can't tell them it'll take three days. They expect immediate answers. Our competitors can deliver that - why can't we?"*

2. **Dependency on Operations**
   - **Impact:** High
   - **Description:** Must submit requests to operations team for report generation, creating delays
   - **Quote:** *"I spend half my day chasing operations for reports. If I could just generate them myself, I'd spend that time actually talking to clients."*

3. **Miscommunication**
   - **Impact:** Medium
   - **Description:** Internal handoffs lead to inconsistent client messaging and version control issues
   - **Quote:** *"I've had clients correct me on portfolio returns because I was looking at yesterday's report. That's embarrassing and destroys credibility."*

4. **Lack of Mobile Access**
   - **Impact:** High
   - **Description:** Cannot access critical information during client meetings or site visits
   - **Quote:** *"I'm sitting in a client's office and they ask about last month's attribution. I have to say 'I'll get back to you' because I can't access the portal on my phone. We look behind the times."*

5. **Unprofessional Materials**
   - **Impact:** Medium
   - **Description:** Inconsistent branding and formatting in client deliverables
   - **Quote:** *"Every report I send should look like it came from a world-class asset manager. Right now, some of our materials look like someone threw them together in Excel."*

### User Journey: Client Request Response

**Typical Workflow:**

```
10:00 AM - Client emails requesting YTD performance update
          ↓
10:05 AM - Log into portal on laptop
          ↓
10:07 AM - Navigate to client's mandate
          ↓
10:10 AM - Select "Monthly Performance" report template
          ↓
10:12 AM - Customize date range and benchmark
          ↓
10:13 AM - Preview HSBC-branded PDF
          ↓
10:14 AM - Click "Generate and Email"
          ↓
10:15 AM - System sends report to client with secure link
          ↓
10:16 AM - Email client: "Report sent, please let me know if you need anything else"
```

**Portal Touch Points:**
- **Duration:** 5-10 minutes (target: < 5 minutes)
- **Frequency:** Multiple times daily (5-10 requests/day)
- **Key Actions:** Report selection, customization, generation, distribution
- **Success Criteria:** Client receives professional report within 15 minutes of request

### Portal Feature Priorities

| Feature | Priority | Rationale | Usage Frequency |
|---------|----------|-----------|-----------------|
| Client Reporting | Must Have | Core daily activity responding to client requests | Daily (5-10x) |
| HSBC-Branded Templates | Must Have | Professional image and client expectations | Daily |
| Document Vault | Must Have | Quick access to client materials | Daily |
| Real-Time Performance | Must Have | Answer client questions on-the-spot | Daily |
| Mobile Access | Should Have | Client meetings and travel | 2-3x/week |
| Secure Email Distribution | Should Have | Client confidentiality and compliance | Daily |
| Report Customization | Should Have | Different client needs and preferences | Weekly |
| Communication History | Nice to Have | Context for client interactions | As needed |

### Persona Quotes

> **On Client Expectations:**
> *"Our clients don't care about our internal processes. When they ask a question, they expect an answer immediately. The portal needs to make me look good, not hold me back."*

> **On Responsiveness:**
> *"In this business, speed wins. If I can respond to a client in 5 minutes while my competitor takes 3 days, I keep that client. It's that simple."*

> **On Professional Image:**
> *"Every interaction with a client is a chance to reinforce that we're a premium, sophisticated manager. Our technology should make us look cutting-edge, not outdated."*

> **On Independence:**
> *"I don't want to depend on other teams for basic client service. Give me the tools to serve my clients myself, and I'll deliver better results."*

---

## Persona 4: Quantitative Analyst / Research Analyst

### Profile Card

| Attribute | Details |
|-----------|---------|
| **Persona Name** | Kevin Zhang |
| **Age Range** | 26-36 |
| **Job Title** | Senior Quantitative Analyst |
| **Department** | Quantitative Research / Portfolio Analytics |
| **Years of Experience** | 4-10 years in quantitative finance |
| **Education** | Master's/PhD in Finance, Math, Statistics, or Computer Science |
| **Location** | Hong Kong office |

### Background & Context

**Professional Experience:**
- 6+ years in quantitative analysis and financial modeling
- Expert in statistical analysis, risk modeling, and performance attribution
- Builds proprietary models for portfolio construction and risk management
- Supports portfolio managers with data-driven insights
- Familiar with programming (Python, R, SQL) and data analysis tools

**Technical Proficiency:**
- High technical proficiency with programming and analytics tools
- Power user of Excel, Python, R, SQL
- Comfortable with APIs and data extraction
- Prefers flexibility and customization over rigid interfaces
- Self-sufficient in solving technical problems

**Work Environment:**
- Primarily desk-based with deep focus work
- Manages large datasets and complex calculations
- Time-sensitive deliverables during market events
- Collaborates with portfolio managers and risk team
- Continuous learning and model development

### Goals & Motivations

**Primary Goals:**
1. **Accurate Analysis** - Deliver precise, reliable quantitative analysis to support investment decisions
2. **Efficiency** - Minimize time spent on data preparation to maximize time on actual analysis
3. **Model Development** - Build sophisticated models requiring clean, timely data
4. **Insight Generation** - Identify patterns and opportunities through data analysis
5. **Professional Development** - Stay current with quantitative techniques and tools

**Success Metrics:**
- Model accuracy and predictive power
- Analysis turnaround time
- Contribution to investment performance
- Publication of research papers or internal whitepapers

**Motivations:**
- Intellectual challenge of complex problems
- Recognition for analytical insights that drive returns
- Efficiency gains from better tools and data access
- Career advancement through demonstrated expertise

### Needs & Requirements

**Portal Feature Needs:**

1. **Data Export Capabilities**
   - Priority: Critical
   - Export to Excel, CSV for modeling and analysis
   - Bulk data downloads for historical analysis
   - Preserve data formatting and precision
   - Support for large datasets (millions of rows)

2. **API Access**
   - Priority: High
   - Programmatic data retrieval (REST or Python SDK)
   - Authentication tokens for automated scripts
   - Rate limiting appropriate for batch jobs
   - Documentation with code examples

3. **Flexible Dashboards**
   - Priority: Medium
   - Drill-down from summary to detail level
   - Custom date ranges and comparison periods
   - Interactive filtering and pivoting
   - Save custom views and queries

4. **Clean Data**
   - Priority: Critical
   - Validated data requiring minimal preprocessing
   - Consistent formats and definitions
   - Clear documentation of calculation methodologies
   - No missing values or obvious errors

5. **Version Control**
   - Priority: Medium
   - Track data revisions and restatements
   - Access historical snapshots of data
   - Understand what changed and why

**Data Requirements:**
- Portfolio positions, transactions, and returns
- Benchmark data and factor exposures
- Risk analytics (volatility, correlation, VaR)
- Historical data with 5-10 years of history
- High-frequency data (daily or intraday)

**Integration Needs:**
- Clearwater for performance and risk data
- FactSet for market data and analytics
- Direct database access or API for automation

### Pain Points & Frustrations

**Current Challenges:**

1. **Data Latency**
   - **Impact:** High
   - **Description:** Delayed data prevents timely analysis and model updates
   - **Quote:** *"I spend 70% of my time just getting the data ready for analysis. If I had clean, accessible data through APIs, I could focus on actually generating insights that add value."*

2. **Limited APIs**
   - **Impact:** High
   - **Description:** Manual data extraction wastes time and prevents automation
   - **Quote:** *"I have to manually download Excel files and copy-paste data every day. This is 2025 - why don't I have an API to automate this?"*

3. **Data Quality Issues**
   - **Impact:** Critical
   - **Description:** Errors and inconsistencies force extensive data cleaning
   - **Quote:** *"I can't trust the data until I've validated it myself. Sometimes I find obvious errors that should have been caught upstream. That's wasted time."*

4. **Inflexible Interfaces**
   - **Impact:** Medium
   - **Description:** Cannot customize views or analysis periods for specific research questions
   - **Quote:** *"Pre-built reports are fine for standard questions, but I need to slice and dice the data in ways the report designer never imagined."*

5. **Lack of Documentation**
   - **Impact:** Medium
   - **Description:** Unclear calculation methodologies make it hard to interpret results
   - **Quote:** *"When I see a Sharpe ratio, I need to know: what's the risk-free rate, what's the return period, is it annualized? Without documentation, I can't use the number."*

### User Journey: Monthly Performance Analysis

**Typical Workflow:**

```
9:00 AM - Model update required for monthly investment committee
         ↓
9:05 AM - Log into portal
         ↓
9:10 AM - Navigate to API documentation
         ↓
9:15 AM - Run Python script to extract portfolio returns
         - Last 36 months of data
         - Daily granularity
         - Include benchmark returns
         ↓
9:25 AM - Data validation checks
         - Check for missing dates
         - Verify return calculations
         - Identify outliers
         ↓
9:40 AM - Load data into analysis model
         ↓
10:00 AM - Generate performance attribution
          - Factor analysis
          - Security selection analysis
          - Interaction effects
         ↓
11:00 AM - Create visualizations and summary
         ↓
11:30 AM - Share results with portfolio manager
```

**Portal Touch Points:**
- **Duration:** 30-60 minutes (data access portion)
- **Frequency:** Monthly major analysis, weekly updates
- **Key Actions:** API data extraction, export, validation
- **Success Criteria:** Complete data extraction with < 5% data cleaning effort

### Portal Feature Priorities

| Feature | Priority | Rationale | Usage Frequency |
|---------|----------|-----------|-----------------|
| Data Export (Excel/CSV) | Must Have | Essential for modeling and analysis | Daily |
| API Access | Must Have | Automation and efficiency | Daily |
| Clean, Validated Data | Must Have | Foundation for accurate analysis | Daily |
| Flexible Dashboards | Should Have | Exploratory analysis and hypothesis testing | Weekly |
| Data Documentation | Should Have | Understanding methodologies and definitions | As needed |
| Version Control | Nice to Have | Track data changes and restatements | Monthly |
| Bulk Downloads | Should Have | Historical analysis and backtesting | Monthly |
| Custom Queries | Nice to Have | Specialized research questions | Weekly |

### Persona Quotes

> **On Data Access:**
> *"I spend 70% of my time just getting the data ready for analysis. If I had clean, accessible data through APIs, I could focus on actually generating insights that add value."*

> **On Automation:**
> *"Every manual step in my workflow is a potential error and a waste of time. Give me APIs and I'll automate everything."*

> **On Data Quality:**
> *"Garbage in, garbage out. If I can't trust the source data, my entire analysis is worthless. Data quality is non-negotiable."*

> **On Flexibility:**
> *"Pre-built reports answer yesterday's questions. I need to ask new questions and explore data in ways that haven't been anticipated. Rigid tools hold back innovation."*

---

## Persona 5: CFO / Finance Director / Budget Controller

### Profile Card

| Attribute | Details |
|-----------|---------|
| **Persona Name** | Richard Tan |
| **Age Range** | 42-55 |
| **Job Title** | CFO / Finance Director |
| **Department** | Finance & Accounting |
| **Years of Experience** | 15-25 years in finance and accounting |
| **Education** | MBA, CPA, or equivalent accounting qualification |
| **Location** | Hong Kong office |

### Background & Context

**Professional Experience:**
- 20+ years in finance with progression to senior leadership
- Oversees financial planning, budgeting, and reporting for HSBC AM
- Manages relationships with group finance and external auditors
- Responsible for P&L accuracy and cost control
- Deep understanding of fee structures and revenue recognition

**Technical Proficiency:**
- Expert in Excel and financial reporting tools
- Comfortable with ERP and financial management systems
- Not deeply technical but expects professional-grade tools
- Values accuracy and audit-ability over fancy features
- Relies on finance team for detailed analysis

**Work Environment:**
- Mix of strategic planning and detailed financial review
- Monthly/quarterly reporting cycles with hard deadlines
- Board presentations and investor relations
- Audit season pressure (internal and external)
- Collaboration with business unit heads on budgets

### Goals & Motivations

**Primary Goals:**
1. **Financial Accuracy** - Ensure 100% accurate revenue recognition and cost allocation
2. **Cost Control** - Manage expenses within budget and identify cost savings opportunities
3. **Forecasting** - Provide accurate financial forecasts to group finance and board
4. **Compliance** - Meet all financial reporting and audit requirements
5. **Business Partnership** - Support business units with financial insights and guidance

**Success Metrics:**
- Financial statement accuracy (zero restatements)
- Budget variance (target: ±5%)
- Audit findings (target: zero)
- Forecast accuracy (within 10% of actuals)
- Cost reduction initiatives delivered

**Motivations:**
- Professional reputation for financial integrity
- Avoiding audit issues and restatements
- Recognition for cost savings and efficiency improvements
- Clean audits and positive regulatory feedback

### Needs & Requirements

**Portal Feature Needs:**

1. **Fee Breakdowns** (Post-MVP)
   - Priority: Critical
   - Management fees by client and mandate
   - Performance fees with calculation transparency
   - Transaction fees and cost allocations
   - Historical fee trends and analysis

2. **Forecasting Tools** (Post-MVP)
   - Priority: High
   - Revenue projections based on AUM and fee schedules
   - Scenario analysis for fee rate changes
   - Comparison to budget and prior year
   - Export to financial planning systems

3. **Budget Variance Alerts**
   - Priority: High
   - Automated alerts when fees deviate from forecast
   - Cost allocation tracking
   - Real-time budget consumption
   - Variance explanations and drill-down

4. **Historical Fee Data**
   - Priority: Medium
   - Multi-year fee history for trend analysis
   - Client-level fee details for profitability analysis
   - Fee rate changes over time
   - Revenue recognition audit support

5. **Integration with Financial Systems**
   - Priority: Critical
   - MS Dynamics integration for billing and invoicing
   - Export to ERP for general ledger posting
   - Audit-ready reports and documentation

**Data Requirements:**
- AUM data from Clearwater (fee calculation basis)
- Client fee schedules and billing terms
- Invoice generation and payment tracking
- Cost allocation data
- Historical financial data (5+ years)

**Integration Needs:**
- Clearwater for AUM data
- MS Dynamics for billing and client data
- HSBC internal financial systems
- External auditor access (read-only)

### Pain Points & Frustrations

**Current Challenges:**

1. **Hidden Costs**
   - **Impact:** High
   - **Description:** Costs not immediately visible, making accurate budgeting difficult
   - **Quote:** *"I need complete visibility into our fee structure and costs. When we're off budget, I need to know immediately, not at the end of the quarter when it's too late to correct."*

2. **Reporting Delays**
   - **Impact:** High
   - **Description:** Monthly financial close delayed by incomplete fee data
   - **Quote:** *"We can't close the month until we have final fee calculations. When that's delayed, everything downstream is delayed - including board reporting."*

3. **Forecasting Issues**
   - **Impact:** Medium
   - **Description:** Incomplete or delayed fee data makes revenue forecasting unreliable
   - **Quote:** *"How am I supposed to forecast revenue when I don't have real-time visibility into AUM changes and fee accruals? I'm always working with stale data."*

4. **Manual Fee Calculations**
   - **Impact:** High
   - **Description:** Manual calculations prone to errors, requiring extensive review
   - **Quote:** *"Performance fees are complex with high-water marks and hurdle rates. Manual calculations mean high risk of errors that could cost millions."*

5. **Audit Preparation**
   - **Impact:** Medium
   - **Description:** Difficult to pull together complete documentation for audit trails
   - **Quote:** *"Auditors want to trace every fee dollar from AUM to invoice to payment. Right now, that requires pulling data from five different systems."*

### User Journey: Month-End Financial Close

**Typical Workflow:**

```
Month-End Day 1 (9:00 AM)
         ↓
Log into portal for fee reporting
         ↓
Review fee summary dashboard
- Total fees by type (mgmt, performance, transaction)
- Comparison to prior month and budget
- Identify unusual variances
         ↓
Drill down into variance explanations
- Client-level fee details
- AUM changes driving fee fluctuations
- Fee rate adjustments
         ↓
Export fee summary to Excel
- Prepare journal entries
- Calculate revenue recognition adjustments
         ↓
Upload to ERP system
         ↓
Prepare variance commentary for CFO report
         ↓
Review and approve billing invoices
         ↓
Month-End Close Complete (Target: Day 3)
```

**Portal Touch Points:**
- **Duration:** 2-3 hours (month-end close)
- **Frequency:** Monthly
- **Key Actions:** Dashboard review, variance analysis, export, approval
- **Success Criteria:** Complete fee data available by Day 1, close by Day 3

### Portal Feature Priorities

| Feature | Priority | Rationale | Usage Frequency |
|---------|----------|-----------|-----------------|
| Fee Breakdowns | Must Have | Revenue recognition and financial reporting | Monthly |
| Fee Calculation Accuracy | Must Have | Financial accuracy and audit requirements | Monthly |
| Budget Variance Alerts | Should Have | Proactive cost management | Daily |
| Historical Fee Data | Should Have | Trend analysis and forecasting | Quarterly |
| Forecasting Tools | Should Have | Budget planning and board reporting | Quarterly |
| MS Dynamics Integration | Must Have | Billing and accounts receivable | Monthly |
| Audit Reports | Should Have | External and internal audit support | Quarterly |
| Cost Allocation | Nice to Have | Profitability analysis by client | Quarterly |

### Persona Quotes

> **On Financial Visibility:**
> *"I need complete visibility into our fee structure and costs. When we're off budget, I need to know immediately, not at the end of the quarter when it's too late to correct."*

> **On Accuracy:**
> *"In finance, 99% accurate is not good enough. One error in fee calculations could cost us millions and destroy client trust. It has to be 100% right."*

> **On Audit Readiness:**
> *"Auditors don't care about our system limitations. They expect complete documentation, accurate calculations, and clear audit trails. The portal needs to make audits painless, not painful."*

> **On Efficiency:**
> *"Every hour my finance team spends reconciling fees is an hour they're not spending on strategic analysis. Better tools mean better insights for the business."*

---

## Usage Patterns Summary

### Portal Usage by Persona

| Persona | Usage Frequency | Peak Usage Times | Primary Devices | Average Session Duration |
|---------|----------------|------------------|-----------------|-------------------------|
| Portfolio Director | Daily | 6:30-8:00 AM, 4:00-6:00 PM | Desktop, Tablet | 30-45 min |
| Operations Manager | Daily | 8:00-9:30 AM, Throughout day | Desktop | 60-90 min |
| Client Relations | Multiple daily | Throughout business hours | Desktop, Mobile | 5-15 min per session |
| Quant Analyst | Daily | 9:00 AM-12:00 PM | Desktop | 30-60 min |
| Finance Director | Weekly/Monthly | Month-end (1-3 days) | Desktop | 2-3 hours |

### Feature Importance Matrix

| Feature | Portfolio Director | Operations Manager | Client Relations | Quant Analyst | Finance Director |
|---------|-------------------|-------------------|------------------|---------------|-----------------|
| KPI Dashboard | Critical | High | Medium | Low | Low |
| Client Reporting | High | Medium | Critical | Low | Low |
| Document Inventory | Medium | High | High | Low | Medium |
| Mandate Onboarding | Low | Critical | Medium | Low | Low |
| Audit Trail | Low | Critical | Low | Low | High |
| Data Export | Medium | Medium | High | Critical | High |
| API Access | Low | Low | Low | Critical | Low |
| Fees & Billing | Low | Medium | Low | Low | Critical |

---

## Validation Plan

### Validation Activities

#### Phase 1: User Interviews (Weeks 1-3)

**Target Participants:**
- Portfolio Directors: 5-8 interviews
- Operations Managers: 5-8 interviews
- Client Relations: 8-12 interviews
- Quant Analysts: 5-8 interviews
- Finance Directors: 3-5 interviews

**Interview Topics:**
- Current workflow and pain points
- Portal feature priorities and needs
- Technology proficiency and preferences
- Success criteria and KPIs
- Workflow journey mapping

**Deliverable:** Validated personas with real quotes and insights

#### Phase 2: Workflow Observations (Weeks 2-4)

**Shadow Users:**
- 3-5 users across different personas
- Observe actual daily workflows
- Document manual workarounds and inefficiencies
- Identify automation opportunities

**Deliverable:** Updated user journey maps with actual workflows

#### Phase 3: Persona Validation Workshops (Week 4)

**Workshop Sessions:**
- Separate workshops per business unit
- Present draft personas for validation
- Gather feedback and refinements
- Prioritize features based on business value

**Participants:**
- Business unit leads (Amalia, Joe, Winky)
- Representative users from each persona
- Product owner and project team

**Deliverable:** Stakeholder-approved personas

#### Phase 4: Ongoing Validation

**Continuous Feedback:**
- User feedback during UAT (Q4 2025)
- Usage analytics post-launch
- Quarterly persona review and updates
- Feature adoption tracking

**Deliverable:** Living persona documents updated based on actual usage

### Success Criteria

- [ ] 30+ user interviews completed
- [ ] All personas validated with real user quotes
- [ ] User journey maps documented for top 5 workflows
- [ ] Feature priorities aligned with business value
- [ ] Stakeholder sign-off from business unit leads
- [ ] Persona documents incorporated into product backlog

---

## Document Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-23 | Jason Morrissey | Initial draft based on BRD personas |

---

## Next Steps

1. **Schedule User Interviews** (Week 1)
   - Coordinate with Amalia, Joe, and business unit leads
   - Recruit interview participants
   - Prepare interview guides

2. **Conduct Research** (Weeks 1-4)
   - Complete 30+ user interviews
   - Shadow 5-8 users for workflow observations
   - Document findings and update personas

3. **Validation Workshops** (Week 4)
   - Present personas to stakeholders
   - Gather feedback and refinement
   - Obtain sign-off

4. **Incorporate into Requirements** (Week 5)
   - Update feature specifications based on personas
   - Prioritize backlog aligned with user needs
   - Create user acceptance criteria

---

**END OF DOCUMENT**
