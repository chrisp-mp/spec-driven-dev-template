---
# Jira/Confluence Metadata
confluence:
  space: HSBCREQ
  parent: Business Requirements
  labels: [requirement, business, mvp, client-portal]

jira:
  project: HSBC
  issue_type: Epic
  components: [Requirements, Client Portal]
  labels: [requirement, business, mvp]
  custom_fields:
    deliverable: "D1.0"
    work_package: "WP1"

# Document Metadata
title: "Requirement: HSBC Asset Management Client Portal (MVP)"
status: draft
version: 1.3
author: Lucky Bunao (Initiative Lead: Jason Morrissey)
created: 2025-10-22
last_updated: 2025-10-24
reviewers:
  - Edgar Gehringer
  - Siu Kit FONG
  - Wilson C W TAI
related_docs:
  - requirements/business-requ/mirements/user-personas-am.md
  - requirements/business-requirements/user-personas-life.md
  - requirements/business-requirements/user-personas-wpb.md
  - specifications/features/mandate-onboarding.md
  - specifications/features/kpi-dashboard.md
  - specifications/features/document-inventory.md
  - specifications/features/client-reporting.md
---

# Requirement: HSBC Asset Management Client Portal (MVP)

## Executive Summary

The HSBC Asset Management Client Portal is a unified, cloud-native platform designed to transform fragmented client servicing and reporting infrastructure by centralizing mandate onboarding, reporting, document management, and performance tracking into a secure, scalable solution.

**Priority:** High
**Status:** Draft for Stakeholder Review
**Target Delivery:** Q4 2025 (MVP), H1 2026 (Post-MVP Enhancements)

---

## Problem Statement

### Current Situation

HSBC Asset Management's client servicing and internal operations are severely hindered by a fragmented technology landscape. Critical business functions are distributed across multiple disconnected systems, creating significant operational inefficiencies and business risks.

**Current System Fragmentation:**
- Mandate onboarding workflows scattered across manual processes and disconnected tools
- Client reporting generated through inconsistent, manual methods
- Document management lacks centralized control and version tracking
- Performance data siloed in separate systems (Clearwater, FactSet)
- KPI dashboards built in isolation without unified data sources

**Key Pain Points:**
- **Operational Inefficiency** - Manual processes cause mandate onboarding cycles exceeding 30 days, with significant staff time wasted on data reconciliation
- **Data Access Delays** - Critical client information not available in real-time, impacting decision-making and client service quality
- **Inconsistent Reporting** - Ad-hoc report generation takes hours/days, with inconsistent formats and data quality across client deliverables
- **Increased Operational Risk** - Manual handoffs and lack of audit trails create compliance vulnerabilities and error-prone workflows
- **Financial Losses** - System inefficiencies have contributed to measurable financial losses through missed SLAs, client dissatisfaction, and operational overhead
- **Diminished Client Experience** - Slow response times, delayed reporting, and inability to provide self-service access damage client relationships

### Desired Outcome

A unified HSBC Client Portal that provides:

**Single Source of Truth:**
- Centralized platform integrating all client interaction touchpoints
- Real-time data synchronization across all systems (Clearwater, Appian, Seismic, Qlik Sense, MS Dynamics)
- Consistent data definitions and business logic across all modules

**Streamlined Operations:**
- Automated mandate onboarding workflows reducing cycle time by 25% (target ≤ 30 days)
- Self-service client reporting generation in under 5 minutes for 90% of users
- Real-time KPI dashboards with 99% on-time data refresh by 6:00 AM HKT

**Enhanced Client Experience:**
- Modern, intuitive digital interface aligned with HSBC design standards
- Persona-based access providing role-appropriate functionality
- Secure self-service access to documents, reports, and performance data

**Expected Benefits:**
- **Operational Efficiency** - 25% reduction in mandate onboarding time, 50% reduction in manual reporting effort
- **Data Quality & Transparency** - Single source of truth eliminating data reconciliation issues, full audit trails for compliance
- **Client Satisfaction** - Improved NPS scores through faster service delivery, self-service capabilities, and modern digital experience
- **Risk Reduction** - Automated workflows, comprehensive audit logging, and standardized processes reduce operational and compliance risk
- **Cost Savings** - Reduced manual effort, fewer errors, and improved resource allocation delivering measurable ROI

### Business Impact

**If we solve this:**
- Establish market-leading digital client experience differentiating HSBC AM in competitive landscape
- Reduce operational costs through automation and elimination of manual reconciliation
- Improve compliance posture with comprehensive audit trails and standardized processes
- Enable data-driven decision making through real-time analytics and unified reporting
- Increase client retention and satisfaction through superior service delivery
- Create scalable platform foundation for future digital capabilities

**If we don't solve this:**
- Continue bleeding clients to competitors with superior digital capabilities
- Maintain high operational costs from manual processes and system inefficiencies
- Face increasing compliance risk from fragmented systems and incomplete audit trails
- Miss business opportunities due to inability to make timely, data-driven decisions
- Experience continued financial losses from SLA breaches and operational errors
- Damage HSBC AM reputation through poor client experience and service quality

---

## Stakeholders

### Primary Stakeholders

| Stakeholder | Role | Interest | Influence |
|-------------|------|----------|-----------|
| Edgar Gehringer | APAC COO | Project sponsor; strategic oversight; final approval authority | High |
| Siu Kit FONG | APAC Head, IT | Technical alignment with HSBC IT architecture; infrastructure decisions | High |
| Marvis H Y Lau | Programme Manager | Business transformation and change management; organizational adoption | High |
| Wilson C W TAI | Lead Architect & Lead BA | System design and architecture; technical sign-off authority | High |
| Amardeep Swami | Senior Consultant Specialist | Technical guidance and system design expertise | Medium |
| Jason Morrissey | Initiative Lead | Vendor sponsor; AM expertise and project oversight; final approval | High |
| Amalia Wong | Senior Manager, Client Services | Client servicing requirements and operational workflows | Medium |
| Joe Chan | Head of Wholesale Distribution | Wholesale client requirements and sales portal functionality | Medium |
| Winky Leung | Senior Consultant, Life Insurance Solutions | Life Insurance product requirements and integration needs | Medium |

### End Users

**User Group 1: Internal HSBC AM Staff**
- **Size:** ~100-200 users across operations, client services, portfolio management, compliance
- **Frequency of Use:** Daily for core operations staff; weekly/monthly for management and oversight roles
- **Technical Proficiency:** Medium - comfortable with business applications, requires intuitive interfaces

**User Group 2: HSBC Life Insurance Team**
- **Size:** ~50-75 users focused on insurance mandate management
- **Frequency of Use:** Daily for mandate tracking and reporting
- **Technical Proficiency:** Medium - requires insurance-specific workflows and data views

**User Group 3: HSBC WPB (Wealth and Personal Banking) Team**
- **Size:** ~50-100 users managing retail client portfolios
- **Frequency of Use:** Daily for client reporting and portfolio monitoring
- **Technical Proficiency:** Medium to High - analytical users requiring data export and customization

---

## User Personas

> **📄 Detailed Persona Documents:**
> - **[HSBC AM Internal Staff Personas](user-personas-am.md)** - Complete, detailed personas for Portfolio Directors, Operations Managers, Client Relations, Analysts, and Finance Directors (Ready for validation)
> - **[HSBC Life Insurance Personas](user-personas-life.md)** - Placeholder document requiring input from Winky and Life Insurance team
> - **[HSBC WPB Personas](user-personas-wpb.md)** - Placeholder document requiring input from Joe and WPB Wholesale team
>
> The summaries below provide an overview. See the linked documents for complete persona details including user journeys, pain points, feature priorities, and validation plans.

### Persona 1: Portfolio Director / Head of Investments

**Background:**
- **Demographics:** 40-55 years old, senior management level, investment management department
- **Experience:** 15-25 years in asset management, strong financial background, moderate technical proficiency
- **Goals:** Maximize portfolio performance, ensure risk management, maintain client satisfaction, drive strategic initiatives

**Needs:**
- Performance dashboards showing real-time portfolio metrics (returns, Sharpe ratio, alpha, beta, tracking error)
- Risk views with VaR, volatility, drawdown analysis across all mandates
- Customizable reports for board presentations and client meetings
- Secure access to sensitive client and performance data
- Benchmark comparisons and attribution analysis
- Export capabilities to PDF, Excel, PowerPoint for presentations

**Pain Points:**
- Delays in reporting prevent timely strategic decisions
- Lack of transparency across portfolio data sources
- Difficulty reconciling data from multiple systems
- Cannot easily compare performance across different mandates
- Time-consuming manual report preparation for client meetings

**Quote:** "I need to see the full picture of our portfolio performance in real-time, not wait days for reports that may already be outdated. When a client calls, I should have all the answers at my fingertips."

### Persona 2: Operations Manager / Compliance / Risk

**Background:**
- **Demographics:** 35-50 years old, middle to senior management, operations/compliance department
- **Experience:** 10-20 years in operations or compliance, strong process focus, moderate technical skills
- **Goals:** Ensure smooth operations, maintain regulatory compliance, manage internal controls, reduce operational risk

**Needs:**
- Audit trails for all system actions and data changes
- Compliance dashboards showing regulatory status and potential issues
- Access controls ensuring data security and privacy
- Downloadable reports for audit and regulatory submissions
- SLA monitoring and breach alerting
- Version control for all documents and reports

**Pain Points:**
- Data silos make compliance monitoring difficult
- Manual reconciliations are time-consuming and error-prone
- Tool integration challenges create operational inefficiencies
- Difficult to generate comprehensive audit reports
- Lack of real-time visibility into process status and bottlenecks

**Quote:** "We can't afford compliance failures. I need complete visibility into who accessed what data, when they accessed it, and what they did with it. Our audit trail must be bulletproof."

### Persona 3: Client Relations / Institutional Sales

**Background:**
- **Demographics:** 30-45 years old, client-facing role, sales/relationship management department
- **Experience:** 8-15 years in institutional sales or client services, strong communication skills, moderate technical proficiency
- **Goals:** Maintain strong client relationships, respond quickly to client requests, deliver high-quality service, win new mandates

**Needs:**
- HSBC-branded reports ready for immediate client distribution
- Document vault with all client materials organized and accessible
- Real-time updates on mandate status and portfolio performance
- Messaging/notification tools for client communication
- Self-service report generation to reduce dependency on operations team
- Mobile-friendly access for client meetings on-the-go

**Pain Points:**
- Ad-hoc reporting demands require hours/days of manual work
- Delays in getting information from operations damage client trust
- Miscommunication between teams leads to inconsistent client messaging
- Cannot provide instant answers to client questions
- Lack of professional, branded materials for client presentations

**Quote:** "When a client asks for a custom report, I can't tell them it'll take three days. They expect immediate answers. Our competitors can deliver that - why can't we?"

### Persona 4: Quant / Data / Research Analyst

**Background:**
- **Demographics:** 25-40 years old, individual contributor to senior analyst, quantitative analysis department
- **Experience:** 3-12 years in quantitative finance, strong technical and analytical skills, high technical proficiency
- **Goals:** Build accurate models, analyze risk/return profiles, work efficiently with large datasets, deliver actionable insights

**Needs:**
- Exportable datasets in Excel, CSV formats for modeling
- API access for programmatic data retrieval
- Flexible dashboards with drill-down capabilities
- Data versioning to track changes over time
- Clean, validated data requiring minimal preprocessing
- Fast query performance on large datasets

**Pain Points:**
- Data latency delays analysis and reporting
- Limited APIs force manual data extraction
- Time lost cleaning and reconciling data from multiple sources
- Inconsistent data formats across systems
- Cannot automate recurring analysis workflows

**Quote:** "I spend 70% of my time just getting the data ready for analysis. If I had clean, accessible data through APIs, I could focus on actually generating insights that add value."

### Persona 5: CFO / Finance Director / Budget Controller

**Background:**
- **Demographics:** 40-55 years old, senior management level, finance department
- **Experience:** 15-25 years in finance and accounting, strong business acumen, moderate technical proficiency
- **Goals:** Manage finances effectively, control costs, ensure accurate budgeting and forecasting, maintain financial compliance

**Needs:**
- Fee breakdowns showing management, performance, and transaction fees
- Forecasting tools for budget planning
- Alerts for budget variances and cost overruns
- Historical fee data for trend analysis
- Integration with financial systems (MS Dynamics)
- Cost allocation reports by client/mandate/team

**Pain Points:**
- Hidden costs not immediately visible in current systems
- Reporting delays prevent accurate forecasting
- Forecasting issues due to incomplete or delayed fee data
- Manual fee calculations prone to errors
- Difficulty tracking costs across fragmented systems

**Quote:** "I need complete visibility into our fee structure and costs. When we're off budget, I need to know immediately, not at the end of the quarter when it's too late to correct."

---

## Use Cases

### Use Case 1: Generate Ad-Hoc Client Report

**Actor:** Client Relations Manager
**Goal:** Create and deliver a custom performance report to institutional client within 5 minutes
**Frequency:** Daily - multiple requests per user

**Preconditions:**
- User logged into portal with appropriate client access permissions
- Client mandate data available in Clearwater
- Report templates configured in system

**Main Flow:**
1. User navigates to Client Reporting module
2. User selects client from dropdown list (filtered by user permissions)
3. User selects report template (monthly performance, quarterly review, custom)
4. User configures report parameters (date range, benchmark, holdings detail level)
5. System retrieves data from Clearwater in real-time
6. System generates HSBC-branded PDF report within 30 seconds
7. User previews report for accuracy
8. User clicks "Send to Client" which emails secure link
9. System logs report generation in audit trail
10. Result: Client receives professional report within 5 minutes of request

**Alternative Flows:**
- **Alt 1: Custom Template** - User creates new template using report builder, saves for future use
- **Alt 2: Schedule Recurring Report** - User schedules report to auto-generate and send monthly

**Exception Flows:**
- **Error 1: Data Not Available** - System shows error message, alerts operations team, logs incident
- **Error 2: Clearwater Connection Failure** - System falls back to cached data with staleness warning

**Postconditions:**
- Report saved in document inventory with version control
- Client access logged in audit trail
- Report available for future reference

### Use Case 2: Track Mandate Onboarding Progress

**Actor:** Operations Manager
**Goal:** Monitor all active mandate onboardings and identify bottlenecks
**Frequency:** Daily monitoring

**Preconditions:**
- Active mandate onboarding workflows in Appian
- User has operations manager permissions
- SLA thresholds configured in system

**Main Flow:**
1. User navigates to Mandate Onboarding Dashboard
2. System displays Gantt chart view of all active onboardings
3. User filters view by client, status, owner, or SLA risk
4. User clicks on specific mandate to see detailed checklist
5. System shows task owners, completion status, and timeline
6. User identifies tasks behind schedule (highlighted in red)
7. User clicks bottleneck task to see details and history
8. User reassigns task or escalates to manager
9. System sends notification to new task owner
10. Result: Bottleneck addressed, onboarding stays on track

**Alternative Flows:**
- **Alt 1: Kanban View** - User switches to Kanban board for workflow-focused view
- **Alt 2: Add Task Comment** - User adds comment to task with context for team

**Exception Flows:**
- **Error 1: Appian Webhook Delay** - System shows last update timestamp, refreshes when webhook received
- **Error 2: Task Reassignment Failure** - System queues notification for retry, alerts user

**Postconditions:**
- Task reassignments logged in audit trail
- Email notifications sent to relevant parties
- Dashboard updated to reflect current status

### Use Case 3: Monitor KPI Dashboard

**Actor:** Portfolio Director
**Goal:** Review daily portfolio performance and risk metrics across all mandates
**Frequency:** Daily morning review

**Preconditions:**
- Clearwater data refreshed by 6:00 AM HKT
- User has portfolio director permissions
- Qlik Sense dashboards configured with user's mandates

**Main Flow:**
1. User logs into portal at 7:00 AM
2. User navigates to KPI Management Dashboard
3. System loads embedded Qlik Sense visualizations within 3 seconds
4. User views summary cards showing total AUM, YTD performance, risk metrics
5. User drills down into specific mandate performance
6. User compares actual vs. benchmark performance
7. User reviews attribution analysis showing performance drivers
8. User identifies underperforming mandate requiring attention
9. User exports detailed analysis to PowerPoint for team meeting
10. Result: Informed decisions ready for morning team standup

**Alternative Flows:**
- **Alt 1: Mobile Access** - User accesses dashboard from tablet during commute
- **Alt 2: Custom Date Range** - User changes analysis period to QTD or YTD

**Exception Flows:**
- **Error 1: Data Refresh Failure** - System displays staleness warning, shows last refresh time, sends alert to operations
- **Error 2: Export Timeout** - System queues export job, emails download link when complete

**Postconditions:**
- Dashboard interactions logged for audit
- Export saved to user's document library
- User engagement metrics tracked for system analytics

### Use Case 4: Access Client Documents

**Actor:** Compliance Officer
**Goal:** Retrieve all signed Investment Management Agreements (IMAs) for audit review
**Frequency:** Monthly for compliance audits

**Preconditions:**
- Documents uploaded to Seismic CMS
- User has compliance officer permissions
- Document classification tags configured

**Main Flow:**
1. User navigates to Client Document Inventory
2. User applies filters: Document Type = "IMA", Status = "Signed", Date Range = "Last 12 months"
3. System queries Seismic and returns filtered document list within 2 seconds
4. User reviews document list with metadata (client, date, version, owner)
5. User selects multiple documents using checkboxes
6. User clicks "Bulk Download" to retrieve all selected documents
7. System packages documents into ZIP file
8. User downloads ZIP containing all IMAs with preserved folder structure
9. User verifies document completeness
10. Result: All required audit documents retrieved efficiently

**Alternative Flows:**
- **Alt 1: Document Preview** - User clicks document to preview in browser before downloading
- **Alt 2: Save Search** - User saves filter criteria for monthly recurring use

**Exception Flows:**
- **Error 1: Missing Documents** - System highlights gaps in document coverage, suggests related documents
- **Error 2: Access Denied** - System logs denied access attempt, shows request approval workflow

**Postconditions:**
- Document access logged in audit trail with timestamp and user identity
- Download activity tracked for compliance reporting
- User search patterns captured for system optimization

---

## Functional Requirements

### Core Functionality

**REQ-F-001:** Role-Based Access Control (MVP)
- **Priority:** Must Have
- **Rationale:** Security and data privacy require granular control over user access based on job role and client assignments
- **Acceptance Criteria:**
  - [ ] Users assigned to predefined personas (Portfolio Director, Operations Manager, Client Relations, Analyst, Finance)
  - [ ] Access levels enforced based on persona with read/write/admin permissions
  - [ ] User can only access clients/mandates they are explicitly assigned to
  - [ ] System logs all access attempts with user identity, timestamp, and accessed resources
  - [ ] Admin interface allows role assignment and permission management

**REQ-F-002:** Document Upload and Classification (MVP)
- **Priority:** Must Have
- **Rationale:** Centralized document management essential for compliance, audit, and operational efficiency
- **Acceptance Criteria:**
  - [ ] Support document upload: PDF, DOCX, XLSX, PPTX up to 50MB file size
  - [ ] Auto-tagging by document type using ML classification or metadata rules
  - [ ] Version control maintains full history of document revisions
  - [ ] All upload/edit/delete actions logged in audit trail
  - [ ] Documents searchable by metadata (type, client, date, owner)

**REQ-F-003:** Mandate Onboarding Workflow Tracking (MVP)
- **Priority:** Must Have
- **Rationale:** Real-time visibility into onboarding status critical for meeting SLAs and client expectations
- **Acceptance Criteria:**
  - [ ] Dashboard displays all active onboarding workflows from Appian
  - [ ] Gantt chart and Kanban board views available
  - [ ] Task management showing owner, status, due date, dependencies
  - [ ] SLA monitoring with red highlighting for at-risk tasks
  - [ ] Dashboard updates within 30 seconds of Appian webhook triggers
  - [ ] Email/in-app notifications for task assignments and SLA breaches

**REQ-F-004:** KPI Dashboard with Embedded Analytics (MVP)
- **Priority:** Must Have
- **Rationale:** Real-time performance visibility enables data-driven decision making and proactive portfolio management
- **Acceptance Criteria:**
  - [ ] Embedded Qlik Sense dashboards load within 3 seconds
  - [ ] Performance metrics displayed: YTD return, Sharpe ratio, alpha, beta, tracking error
  - [ ] Risk metrics displayed: VaR, volatility, maximum drawdown
  - [ ] Benchmark comparison and attribution analysis available
  - [ ] Data refreshed daily by 6:00 AM HKT with 99% on-time SLA
  - [ ] Export to PDF, Excel, PowerPoint within 10 seconds
  - [ ] Access restricted to user's assigned mandates

**REQ-F-005:** Client Report Generation
- **Priority:** Must Have
- **MVP Scope:**
  - Clearwater test SSO and integration only
  - Basic report viewing capabilities
  - Authentication testing and access controls
- **Post-MVP Scope:**
  - Full reporting automation with scheduled and ad-hoc reports
  - HSBC-branded templates
  - Secure email delivery
  - FactSet Digital Portal integration for WPB clients
  - Version history and audit trail
- **Rationale:** Automated reporting reduces manual effort and ensures consistent, branded client deliverables
- **Acceptance Criteria (Post-MVP):**
  - [ ] Report builder interface with drag-drop components
  - [ ] HSBC-branded templates for standard report types
  - [ ] Ad-hoc report generation completes in under 5 minutes
  - [ ] Standard template reports complete in under 30 seconds
  - [ ] Scheduled report automation with email delivery
  - [ ] Secure email delivery with expiring links
  - [ ] Version history tracks all report generations
  - [ ] Access limited to assigned clients per user permissions

**REQ-F-006:** User Administration (MVP)
- **Priority:** Must Have
- **Rationale:** Efficient user lifecycle management ensures security, compliance, and operational efficiency
- **Acceptance Criteria:**
  - [ ] User provisioning completes within 5 minutes of request
  - [ ] Role assignment interface for persona and client access
  - [ ] Integration with HSBC HR systems for automated provisioning/de-provisioning
  - [ ] Terminated users deactivated within 24 hours of HR system update
  - [ ] Delegation capability for temporary access transfer
  - [ ] Quarterly access review reports generated automatically
  - [ ] All user administration actions logged in audit trail

**REQ-F-007:** Fees and Billing Calculation (Post-MVP - Critical)
- **Priority:** Critical (Post-MVP)
- **Rationale:** Automated fee calculation critical for revenue accuracy, client trust, and operational efficiency
- **Fee Calculation Formulas:**
  - **Management Fees:** `AUM × Annual Rate ÷ 12` (monthly calculation)
  - **Performance Fees:** `(Portfolio Return - Benchmark Return) × AUM × Fee Rate` (subject to high-water mark and hurdle rate)
  - **Transaction Fees:** Per-trade basis as per client agreement
- **Approval Workflow Stages:**
  1. Finance Review – Validate fee calculations
  2. CFO Approval – Authorize invoice generation
  3. Client Notification – Secure delivery via portal
- **Acceptance Criteria:**
  - [ ] Fee calculations for management, performance, and transaction fees
  - [ ] 100% accuracy validated against Clearwater AUM data
  - [ ] Invoice generation with approval workflow stages implemented
  - [ ] Invoices auto-generated per billing cycle schedule (monthly/quarterly)
  - [ ] Payment tracking and reconciliation with MS Dynamics Finance
  - [ ] Payment status updated within 24 hours of receipt
  - [ ] All billing actions logged with full audit trail
  - [ ] Historical fee records maintained for regulatory compliance

**REQ-F-008:** Notification and Alert System (Post-MVP)
- **Priority:** Should Have
- **Rationale:** Proactive notifications improve response times and ensure critical issues don't go unnoticed
- **Acceptance Criteria:**
  - [ ] Email and in-app notification delivery within 5 minutes of trigger event
  - [ ] Escalation rules configurable by event type and severity
  - [ ] Daily digest summaries sent at user-configured time
  - [ ] User-configurable notification preferences (email, in-app, frequency)
  - [ ] SLA breach alerts with escalation to management
  - [ ] Data refresh failure alerts to operations team

### Data Requirements

**REQ-D-001:** Clearwater Performance Data Integration
- **Description:** Daily portfolio performance, AUM, risk metrics, benchmark data from Clearwater
- **Source:** Clearwater Analytics platform via ETL pipeline
- **Format:** Structured data via API/ETL with defined schema for positions, transactions, performance
- **Quality:** 99% data refresh completion by 6:00 AM HKT, data validation rules enforce completeness and accuracy

**REQ-D-002:** Appian Workflow Status Data
- **Description:** Mandate onboarding task status, owners, timelines, completion rates
- **Source:** Appian BPM platform via webhook and API
- **Format:** JSON webhook payloads with task metadata, REST API for queries
- **Quality:** Real-time updates within 30 seconds, webhook retry logic ensures no missed updates

**REQ-D-003:** Seismic Document Metadata
- **Description:** Document classifications, version history, access logs, retention policies
- **Source:** Seismic CMS via bi-directional API
- **Format:** RESTful API with JSON metadata exchange
- **Quality:** Bi-directional sync ensures consistency, metadata validation on upload

**REQ-D-004:** MS Dynamics Client and Billing Data
- **Description:** Client contact information, billing schedules, invoice history, payment status
- **Source:** Microsoft Dynamics CRM via secure API
- **Format:** REST API with JSON/XML payloads
- **Quality:** Real-time query capability, daily batch sync for historical data

**REQ-D-005:** HSBC HR System User Data
- **Description:** Employee status, role changes, organizational structure, termination dates
- **Source:** HSBC internal HR systems via API or secure file transfer
- **Format:** Structured user records with standard HSBC employee identifiers
- **Quality:** Daily synchronization for user lifecycle management, real-time updates for terminations

### Integration Requirements

**REQ-I-001:** Clearwater ETL Pipeline Integration
- **System:** Clearwater Analytics
- **Purpose:** Daily portfolio performance, AUM, and risk data refresh
- **Method:** ETL pipeline with daily batch processing
- **Frequency:** Daily at 3:00 AM HKT with completion target by 6:00 AM HKT

**REQ-I-002:** Appian Workflow Integration
- **System:** Appian BPM
- **Purpose:** Real-time mandate onboarding status and task management
- **Method:** Webhook for event-driven updates + REST API for queries
- **Frequency:** Real-time webhooks for status changes, API calls on-demand

**REQ-I-003:** Seismic Document Management Integration
- **System:** Seismic CMS
- **Purpose:** Centralized document storage, versioning, and metadata management
- **Method:** REST API (MVP: read-only sync; Post-MVP: bi-directional)
- **MVP Scope:** Read-only sync for document retrieval and metadata access
- **Post-MVP Scope:** Full bi-directional updates for document upload and version control
- **Frequency:** Real-time for document operations, periodic sync for bulk metadata
- **Authentication:** OAuth 2.0 or HSBC-approved token exchange

**REQ-I-004:** Qlik Sense Analytics Embedding
- **System:** Qlik Sense
- **Purpose:** Interactive KPI dashboards and performance analytics
- **Method:** Embedded iframe with SSO passthrough
- **Frequency:** Real-time user interactions, data refresh per Clearwater schedule

**REQ-I-005:** MS Dynamics Integration (Post-MVP)
- **System:** Microsoft Dynamics (CRM and Finance modules)
- **Purpose:**
  - **MS Dynamics CRM:** Client queries, complaints, and relationship management
  - **MS Dynamics Finance:** Invoice generation, payment tracking, and billing reconciliation
- **Method:** REST API with secure data exchange
- **Authentication:** OAuth 2.0 or HSBC-approved token exchange
- **Frequency:** Real-time for invoice generation, batch sync for historical records

**REQ-I-006:** HSBC SSO and MFA Integration
- **System:** HSBC Internal Identity Federation
- **Purpose:** Secure user authentication and authorization
- **Method:** Internal identity federation (SAML 2.0 or OAuth 2.0)
- **Frequency:** Real-time authentication per user login

**REQ-I-007:** HSBC HR System Integration
- **System:** HSBC Internal HR Systems
- **Purpose:** User provisioning and de-provisioning lifecycle management
- **Method:** API or secure file transfer (SFTP)
- **Frequency:** Daily batch for routine updates, real-time for terminations

---

## Non-Functional Requirements

### Performance

**REQ-P-001:** Dashboard Load Time
- Maximum 3 seconds to load KPI Management Dashboard for 95% of requests
- Rationale: Users expect responsive interfaces; delays impact productivity and user adoption

**REQ-P-002:** Report Generation Time
- Ad-hoc reports complete in under 5 minutes for 90% of requests
- Standard template reports complete in under 30 seconds for 95% of requests
- Rationale: Client-facing staff require fast turnaround to meet client expectations and SLAs

**REQ-P-003:** Data Refresh SLA
- 99% on-time data refresh from Clearwater by 6:00 AM HKT daily
- Rationale: Morning portfolio reviews require current data; delays impact business decisions

**REQ-P-004:** Concurrent User Capacity
- Handle 200 concurrent users without performance degradation
- Process 100 report generation requests per minute
- Rationale: Peak usage during market open and month-end requires system scalability

**REQ-P-005:** Search Performance
- Document search returns results within 2 seconds for 95% of queries
- Rationale: Users expect instant search results; delays frustrate compliance and research workflows

### Usability

**REQ-U-001:** User Experience Design
- Maximum 3 clicks to complete primary tasks (generate report, view dashboard, upload document)
- Mobile-responsive design for tablet access (phone optimization post-MVP)
- Rationale: Simplified workflows improve adoption and reduce training costs

**REQ-U-002:** Accessibility Compliance
- WCAG 2.1 Level AA compliance for all user interfaces
- Support for screen readers and keyboard navigation
- Rationale: Inclusive design ensures all staff can use system; may be regulatory requirement

**REQ-U-003:** HSBC Design Standards
- All UI components align with HSBC internal design system and branding guidelines
- Consistent navigation, typography, and color schemes across modules
- Rationale: Professional appearance enhances user trust and client-facing deliverables

### Security

**REQ-S-001:** Authentication and Authorization
- SSO integration with HSBC network (post-MVP; temporary credentials for MVP pilot)
- Multi-factor authentication for sensitive operations (financial data access, report distribution)
- Rationale: Enterprise security standards and data protection regulations require robust authentication

**REQ-S-002:** Role-Based Access Control
- Granular permissions based on user persona and client assignments
- Audit logging for all data access and privileged operations
- Rationale: Data privacy and segregation of duties require precise access control

**REQ-S-003:** Data Protection
- Encryption in transit using TLS 1.2+ for all API communications
- Encryption at rest for sensitive data (client information, financial data, documents)
- Rationale: Regulatory compliance (GDPR, HKMA) and client data protection requirements

**REQ-S-004:** Audit Trail
- Comprehensive logging of all user actions (login, data access, document operations, report generation)
- Immutable audit logs retained for 7 years
- Rationale: Regulatory compliance and forensic investigation capability

### Compliance

**REQ-C-001:** Regulatory Compliance
- Compliant with GDPR (EU client data), HKMA regulations, MAS guidelines
- Data retention policies configurable per document type and jurisdiction
- Rationale: Multi-jurisdiction operations require compliance with various regulatory frameworks

**REQ-C-002:** Data Residency
- Client data stored in appropriate geographic regions per regulatory requirements
- Data transfer controls prevent unauthorized cross-border data movement
- Rationale: GDPR and local data protection laws mandate data residency controls

### Reliability

**REQ-R-001:** System Availability
- **99.5% portal uptime SLA** for business-critical operations
- 99.9% uptime target during business hours (6:00 AM - 8:00 PM HKT)
- Planned maintenance windows: Sundays 12:00 AM - 6:00 AM HKT
- Rationale: Critical business operations depend on portal availability during market hours

**REQ-R-002:** Disaster Recovery
- RPO (Recovery Point Objective): 4 hours for data loss
- RTO (Recovery Time Objective): 8 hours for system restoration
- Rationale: Business continuity requires rapid recovery from infrastructure failures

**REQ-R-003:** Data Backup
- Daily incremental backups, weekly full backups
- Backup retention: 30 days online, 7 years archived
- Rationale: Data protection and regulatory compliance require comprehensive backup strategy

---

## Success Metrics

### Key Performance Indicators (KPIs)

**KPI 1:** Mandate Onboarding Cycle Time
- **Current:** 40+ days average end-to-end
- **Target:** ≤ 30 days (25% reduction)
- **Timeline:** Achieve by end of Q1 2026 (3 months post-MVP)
- **Measurement Method:** Automated tracking in Appian from initial request to account activation

**KPI 2:** Report Generation Time
- **Current:** 2-3 hours for ad-hoc reports, 30 minutes for standard reports
- **Target:** 90% of users generate ad-hoc reports in under 5 minutes
- **Timeline:** Achieve by end of MVP pilot (Q4 2025)
- **Measurement Method:** System telemetry tracking report request to delivery time

**KPI 3:** Data Refresh SLA Compliance
- **Current:** 85% on-time (by 8:00 AM HKT)
- **Target:** 99% on-time (by 6:00 AM HKT)
- **Timeline:** Achieve by end of MVP pilot (Q4 2025)
- **Measurement Method:** Automated monitoring of Clearwater ETL completion timestamps

**KPI 4:** User Adoption Rate
- **Current:** N/A (new system)
- **Target:** 80% of target users actively using portal within 60 days of launch
- **Timeline:** Achieve by Q1 2026
- **Measurement Method:** Active users per week / Total provisioned users

**KPI 5:** Client Satisfaction (NPS)
- **Current:** Baseline to be established
- **Target:** NPS ≥ 50 for client-facing portal features
- **Timeline:** Measure quarterly starting Q1 2026
- **Measurement Method:** Quarterly NPS survey of institutional clients

**KPI 6:** Operational Cost Reduction
- **Current:** Baseline FTE effort for reporting and onboarding
- **Target:** 30% reduction in manual effort hours
- **Timeline:** Achieve by H2 2026 (post full deployment)
- **Measurement Method:** Time tracking for key processes before/after portal implementation

### Success Criteria

- [ ] All "Must Have" functional requirements implemented and tested
- [ ] All acceptance criteria met with documented test results
- [ ] User acceptance testing passed with ≥ 85% satisfaction score
- [ ] Performance targets achieved in load testing (200 concurrent users, < 3 sec dashboard load)
- [ ] Security requirements satisfied with penetration testing passed
- [ ] KPI targets on track with baseline measurements established
- [ ] Stakeholder sign-off from Edgar Gehringer (COO), Siu Kit FONG (IT), Wilson TAI (Architecture)
- [ ] Production deployment checklist completed including disaster recovery validation
- [ ] User training completed for all pilot user groups
- [ ] Documentation complete (user guides, admin guides, technical architecture)

---

## Constraints and Assumptions

### Constraints

**Technical Constraints:**
- Must use Google Cloud Platform (GCP) for hosting - migration to HSBC infrastructure post-MVP
- Must integrate with existing vendor platforms without modification to source systems (Appian, Clearwater, Seismic, Qlik Sense, MS Dynamics)
- Limited to web-based responsive design - no native mobile apps in MVP scope
- SSO integration delayed to post-MVP due to HSBC security approval timelines

**Business Constraints:**
- MVP budget: [To be confirmed with sponsor]
- Timeline: Must deliver MVP to pilot users by Q4 2025 (firm deadline)
- Pilot limited to 50-75 users across Life and AM teams
- Cannot disrupt existing operations during implementation

**Resource Constraints:**
- Development team size limited to vendor resources
- HSBC stakeholder availability limited to weekly review meetings
- User acceptance testing window: 4 weeks in Q4 2025

**Regulatory Constraints:**
- Must comply with HKMA, MAS, and GDPR regulations from day one
- Data residency requirements for EU and APAC clients
- Audit trail retention minimum 7 years

### Assumptions

1. **Assumption:** HSBC AM stakeholders will provide timely access to existing systems (Clearwater, Appian, Seismic, Qlik Sense) for integration development
   - **Impact if incorrect:** Integration delays could push MVP delivery into Q1 2026, missing business-critical year-end reporting period
   - **Validation method:** Signed agreements from vendor teams for API access, test environments provisioned by end of Week 2

2. **Assumption:** User personas and access roles will be finalized prior to MVP deployment
   - **Impact if incorrect:** Rework of permissions model could delay deployment by 2-4 weeks, incomplete access controls create security risk
   - **Validation method:** Persona workshops with business units completed by end of Month 1, sign-off from Edgar Gehringer and Marvis Lau

3. **Assumption:** All vendor APIs (Clearwater, MS Dynamics, Seismic) will remain stable during development with backward compatibility maintained
   - **Impact if incorrect:** Breaking API changes require rework of integrations, potentially 2-4 week delays per affected integration
   - **Validation method:** Vendor roadmap reviews, API versioning guarantees in SLAs, change notification agreements

4. **Assumption:** Pilot users will be available for testing and feedback during Q4 2025 UAT period
   - **Impact if incorrect:** Insufficient testing coverage could lead to production issues, poor user experience damaging adoption
   - **Validation method:** Pilot user commitments secured from Amalia (Client Services), Joe (Wholesale), Winky (Life) by end of Month 2

5. **Assumption:** Google Cloud Platform will meet HSBC security and compliance requirements for MVP pilot, with GCP hosting approved by HSBC IT Security by Q3 2025
   - **Impact if incorrect:** Infrastructure changes required mid-project could add 4-8 weeks delay, budget overruns for rearchitecture
   - **Validation method:** HSBC IT architecture review and approval from Siu Kit FONG by end of Month 1

6. **Assumption:** Clearwater data quality sufficient for automated reporting without manual reconciliation
   - **Impact if incorrect:** Manual data cleansing requirements would negate automation benefits, user satisfaction targets missed
   - **Validation method:** Data quality audit of Clearwater extracts, validation rules implemented in ETL pipeline

7. **Assumption:** Clearwater API can support minimum 500 requests/hour rate limit for portal operations
   - **Impact if incorrect:** Performance degradation and data sync delays could impact user experience and SLA compliance
   - **Validation method:** API rate limit testing during integration development, implement request queuing and caching strategies

### Dependencies

- **Dependency 1:** Appian API access and webhook configuration
  - Status: Not Started
  - Owner: Appian vendor team / HSBC AM Operations
  - Required by: Month 2 for integration development

- **Dependency 2:** Clearwater ETL pipeline development and testing
  - Status: Not Started
  - Owner: Clearwater vendor team / HSBC AM Data team
  - Required by: Month 3 for dashboard data availability

- **Dependency 3:** Seismic API access and test environment
  - Status: Not Started
  - Owner: Seismic vendor team / HSBC AM Marketing
  - Required by: Month 2 for document inventory development

- **Dependency 4:** HSBC SSO integration approval and implementation (Post-MVP)
  - Status: Not Started
  - Owner: HSBC IT Security / Siu Kit FONG
  - Required by: Q1 2026 for production rollout

- **Dependency 5:** GCP infrastructure provisioning and security approval
  - Status: Not Started
  - Owner: HSBC IT Infrastructure / Siu Kit FONG
  - Required by: Month 1 for development environment setup

- **Dependency 6:** User persona validation and role definition
  - Status: Not Started
  - Owner: Marvis Lau / Business unit leads
  - Required by: Month 1 for access control design

---

## Risks and Mitigation

| Risk | Probability | Impact | Mitigation Strategy | Owner |
|------|------------|--------|---------------------|-------|
| Delays in vendor integration (Appian, Seismic, Clearwater) cause missed MVP timeline | Medium | High | Use placeholder UI with manual updates for MVP; prioritize critical integrations (Clearwater, Appian) over nice-to-have (full Seismic sync); establish weekly vendor coordination calls | Jason Morrissey |
| Incomplete or delayed persona validation leads to misaligned access controls and poor UX | High | High | Socialize early persona drafts with business units in Month 1; build flexible role mapping allowing post-launch adjustments; conduct user workshops every 2 weeks | Marvis Lau |
| Data refresh failures from Clearwater impact KPI dashboard accuracy and client reporting | Medium | High | Implement nightly ETL fallback using alternate data source; alert system for data latency with escalation to operations; maintain 24-hour cache for graceful degradation | Wilson TAI |
| SSO/MFA integration delays create security gaps or force manual login workarounds | Medium | Medium | Use temporary login credentials for MVP pilot users; escalate with HSBC IT (Siu Kit FONG) for priority support; implement MFA as interim solution if SSO unavailable | Siu Kit FONG |
| Scope creep during MVP phase causes timeline and budget overruns | High | High | Enforce strict change control with Edgar Gehringer approval for any scope additions; document out-of-scope items clearly in BRD; hold weekly scope review meetings | Jason Morrissey |
| Limited stakeholder engagement leads to misalignment on requirements and delayed approvals | Medium | Medium | Schedule regular check-ins (weekly) with key stakeholders; use visual demos and prototypes to drive engagement; escalate blockers to Edgar Gehringer | Marvis Lau |
| Regulatory changes during build require rework and compliance delays | Low | Medium | Monitor HKMA, MAS, GDPR regulatory updates monthly; design portal with flexible reporting and audit capabilities allowing configuration changes; maintain compliance buffer in timeline | Wilson TAI |
| Clearwater data quality issues require manual intervention, negating automation benefits | Medium | High | Conduct data quality audit in Month 1; implement data validation rules in ETL pipeline; establish data governance process with Clearwater vendor | Wilson TAI |
| User adoption fails due to poor training or change resistance | Medium | High | Develop comprehensive training program with role-specific content; identify power users as champions; provide ongoing support through helpdesk and office hours | Marvis Lau |
| GCP infrastructure fails to meet HSBC security requirements, forcing platform change mid-project | Low | Very High | Complete HSBC IT security review and approval in Month 1 before development starts; document migration path to HSBC infrastructure for post-MVP; maintain vendor-agnostic architecture | Siu Kit FONG |
| Data privacy compliance (GDPR, local HK regulations) violations lead to regulatory penalties | Medium | High | Engage legal and compliance teams early in design phase; implement data residency controls; conduct privacy impact assessments; ensure audit trail retention compliance (7 years minimum) | Wilson TAI / Compliance |

---

## Out of Scope

**Explicitly excluded from MVP and Post-MVP phases:**

- **Source System Modifications** - No development or modification of Appian, Clearwater, Seismic, Qlik Sense, MS Dynamics platforms. Portal integrates with systems as-is via APIs.
  - Rationale: Vendor system changes outside project control and budget

- **Native Mobile Applications** - No iOS/Android native apps. Mobile access via responsive web design only.
  - Rationale: MVP focuses on desktop workflows; native apps require significant additional investment

- **External Client Portal Access** - No self-service portal for external institutional clients. Portal serves internal HSBC AM staff only.
  - Rationale: External client access requires additional security, legal, compliance considerations beyond MVP scope

- **Infrastructure Migration to HSBC Internal Systems** - MVP hosted on GCP. Migration to HSBC on-premise infrastructure is post-MVP future phase.
  - Rationale: HSBC infrastructure approval and migration timelines extend beyond MVP delivery window

- **Real-Time Trading or Order Management** - No integration with trading systems or order execution platforms.
  - Rationale: Trading workflows have separate systems; portal focuses on reporting and client service

- **CRM Migration** - No migration of existing CRM data or replacement of MS Dynamics as system of record.
  - Rationale: CRM integration for read-only access to client/billing data; full CRM functionality outside scope

- **Email/Communication Platform** - No replacement of Outlook/Teams for client communication. Portal provides notifications only.
  - Rationale: Enterprise communication tools managed by HSBC IT; portal complements but doesn't replace

- **Data Warehouse/Lake Development** - No creation of central data warehouse. Portal consumes data from existing sources (Clearwater, etc.).
  - Rationale: Data architecture initiatives are separate strategic programs with different timelines

---

## Open Questions

1. **Question:** What is the exact MVP budget allocation and payment schedule?
   - **Decision Needed By:** End of Week 1
   - **Owner:** Edgar Gehringer / Jason Morrissey
   - **Status:** Open

2. **Question:** Can Clearwater guarantee 99% on-time data refresh by 6:00 AM HKT, or do we need to adjust SLA targets?
   - **Decision Needed By:** End of Month 1
   - **Owner:** Wilson TAI / Clearwater vendor
   - **Status:** Open

3. **Question:** Will HSBC IT approve GCP hosting for MVP, or must we use on-premise infrastructure from day one?
   - **Decision Needed By:** End of Week 2
   - **Owner:** Siu Kit FONG
   - **Status:** Open

4. **Question:** What are the specific HSBC Life insurance requirements that differ from general AM requirements?
   - **Decision Needed By:** End of Month 1
   - **Owner:** Winky / Marvis Lau
   - **Status:** Open

5. **Question:** Do we need to support multi-language interface (English, Traditional Chinese) for MVP?
   - **Decision Needed By:** End of Month 1
   - **Owner:** Marvis Lau / User representatives
   - **Status:** Open

6. **Question:** What is the disaster recovery RTO/RPO requirements - 8 hours acceptable or must be shorter?
   - **Decision Needed By:** End of Month 1
   - **Owner:** Siu Kit FONG / Edgar Gehringer
   - **Status:** Open

7. **Question:** Should we implement FactSet Digital Portal integration in MVP or defer to post-MVP for WPB requirements?
   - **Decision Needed By:** End of Month 1
   - **Owner:** Joe (WPB) / Jason Morrissey
   - **Status:** Open

8. **Question:** Are there specific HKMA or MAS compliance requirements beyond GDPR that impact portal design?
   - **Decision Needed By:** End of Month 1
   - **Owner:** Compliance team / Wilson TAI
   - **Status:** Open

---

## Approval and Sign-off

| Role | Name | Status | Date | Comments |
|------|------|--------|------|----------|
| Business Owner / Sponsor | Edgar Gehringer | Pending | - | Awaiting BRD review |
| Programme Manager | Marvis H Y Lau | Pending | - | Awaiting persona validation |
| Technical Lead | Wilson C W TAI | Pending | - | Awaiting architecture review |
| IT Head | Siu Kit FONG | Pending | - | Awaiting infrastructure approval |
| Initiative Lead | Jason Morrissey | Pending | - | Awaiting stakeholder feedback |

---

## References

- HSBC Client Portal - BRD MVP.pdf (Source document)
- Clearwater Analytics API Documentation (to be obtained)
- Appian BPM Integration Guide (to be obtained)
- Seismic CMS API Documentation (to be obtained)
- Qlik Sense Embedding Guide (to be obtained)
- HSBC IT Security Standards (to be obtained)
- HKMA Regulatory Guidelines (to be obtained)
- GDPR Compliance Requirements (to be obtained)

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-22 | Jason Morrissey / Lucky Bunao | Initial BRD draft for stakeholder review |
| 1.1 | 2025-10-23 | Claude Code | Translation to structured project-requirements.md template format |
| 1.2 | 2025-10-23 | Claude Code | Added references to separate persona documents (user-personas-am.md, user-personas-life.md, user-personas-wpb.md); Updated Appendix D with persona document status |
| 1.3 | 2025-10-24 | Claude Code | Synchronized with updated BRD-MVP.md: Updated author attribution; Added complete stakeholder names/titles; Clarified Client Reporting MVP scope (test SSO only); Added Seismic phased integration approach; Added fee calculation formulas; Separated MS Dynamics CRM/Finance; Added OAuth 2.0 authentication requirements; Added portal uptime SLA (99.5%); Added Clearwater API rate limit assumption; Added data privacy compliance risk; Updated GCP hosting approval assumption |

---

## Appendix

### Appendix A: User Research Data

**To be completed:** User interviews and surveys with:
- Portfolio Directors (sample size: 5-8 users)
- Operations Managers (sample size: 5-8 users)
- Client Relations staff (sample size: 8-12 users)
- Analysts (sample size: 5-8 users)
- Finance team (sample size: 3-5 users)

Target completion: End of Month 1

### Appendix B: Competitive Analysis

**To be completed:** Analysis of competitor client portals including:
- BlackRock Aladdin Client Portal
- State Street Client Portal
- Northern Trust Client Portal
- BNY Mellon Client Portal

Focus areas: Feature comparison, UX benchmarks, technology stack, integration patterns

Target completion: End of Month 1

### Appendix C: Integration Architecture Diagrams

**To be developed:** Technical architecture diagrams showing:
- High-level system integration architecture
- Data flow diagrams for Clearwater ETL pipeline
- Authentication and authorization flow
- Deployment architecture on GCP

Target completion: End of Month 2

### Appendix D: Detailed User Personas

**✅ Separate persona documents created:**

1. **[user-personas-am.md](user-personas-am.md)** - HSBC AM Internal Staff Personas
   - **Status:** Complete, ready for validation
   - **Contents:** 5 detailed personas with full user journeys, pain points, feature priorities
   - **Personas Included:**
     - Portfolio Director / Head of Investments
     - Operations Manager / Compliance Officer
     - Client Relations Manager / Institutional Sales
     - Quantitative Analyst / Research Analyst
     - CFO / Finance Director / Budget Controller
   - **Next Steps:** Schedule user interviews (25-30 participants) for validation

2. **[user-personas-life.md](user-personas-life.md)** - HSBC Life Insurance Team Personas
   - **Status:** ⚠️ PLACEHOLDER - Requires HSBC Life input
   - **Owner:** Winky (HSBC Life Lead)
   - **Contents:** Questions for Life team, development roadmap, preliminary feature considerations
   - **Next Steps:** Schedule kickoff with Winky, distribute questionnaire, conduct interviews

3. **[user-personas-wpb.md](user-personas-wpb.md)** - HSBC WPB Team Personas
   - **Status:** ⚠️ PLACEHOLDER - Requires HSBC WPB input
   - **Owner:** Joe (WPB Wholesale Lead)
   - **Contents:** Questions for WPB team, FactSet integration decision points, development roadmap
   - **Next Steps:** Schedule kickoff with Joe, clarify FactSet integration timing, conduct interviews

**Validation Timeline:**
- **Week 1:** Kickoff meetings with Life and WPB stakeholders
- **Weeks 2-4:** User interviews and research (all persona groups)
- **Week 4:** Persona validation workshops
- **Month 1 End:** All personas validated and approved

### Appendix E: Module Specifications

**Separate technical specifications to be created:**
- `specifications/features/mandate-onboarding.md`
- `specifications/features/kpi-dashboard.md`
- `specifications/features/document-inventory.md`
- `specifications/features/client-reporting.md`
- `specifications/features/user-administration.md`
- `specifications/features/fees-billing.md` (Post-MVP)

Target completion: End of Month 2

---

**END OF DOCUMENT**
