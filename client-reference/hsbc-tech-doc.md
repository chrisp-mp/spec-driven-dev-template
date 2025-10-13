# Technical Requirements Document

**Project**: HSBC Client Portal MVP

**Audience**: Internal Prive/Synthesis Team

**Version**: 1.0

**Date**: 20 September 2025

---

## Contents

- 1. Service Overview
  - 1.1. Service Description & Purpose
  - 1.2. Service Details
  - 1.3. Design History & Phases
- 2. Requirements
  - 2.1. Users
  - 2.2. User Stories
  - 2.3. Functional Requirements
  - 2.4. Non-Functional Requirements
  - 2.5. Applicable Standards & Regulations
- 3. Assumptions, Risks, Issues & Decisions
  - 3.1. Assumptions, Constraints & Dependencies
  - 3.2. Risks & Issues
  - 3.3. Key Design Decisions & Architecture Principles
  - 3.4. Technical Debt & Deviations from Architecture Principles
- 4. Business Architecture
  - 4.1. Business Context
- 5. Application (Logical) Architecture
  - 5.1. Logical Application Architecture
  - 5.2. Application Technology (Tooling) Viewpoint
  - 5.3. Application Architecture Workload
  - 5.4. Sequence Flows
  - 5.5. Interfaces
  - 5.6. Microservices
  - 5.7. Containerization
  - 5.8. Non-Functional Architecture
  - 5.9. Application Design Patterns & Associated Tooling
  - 5.10. Non-Pattern Components & Exceptions
- 6. Data Architecture
  - 6.1. Data Scope
  - 6.2. External Interfaces: Data Sourcing & Egress Design
  - 6.3. Data Store Components
  - 6.4. Internal Data Flows & Processing
  - 6.5. Data Flow Diagram
  - 6.6. Database & Storage Design Patterns
  - 6.7. Data Model(s) & Data Dictionary
  - 6.8. Data Quality & Data Integrity Requirements
  - 6.9. Data Consumption Scenarios & Components
  - 6.10. Data Entitlements
  - 6.11. Test Data Strategy
- 7. Infrastructure (Physical) Architecture
  - 7.1. Technology Selection
  - 7.2. Environments & Hosting
  - 7.3. Infrastructure Solution Design
  - 7.4. Capability Analysis
  - 7.5. Scalability
  - 7.6. Availability & Recovery
  - 7.7. Operations
  - 7.8. Deployment
  - 7.9. Cloud Services & Configuration
  - 7.10. Cloud Exit Plan
  - 7.11. Infrastructure Patterns
  - 7.12. Non-Pattern Components & Exceptions
- 8. Security Architecture
  - 8.1. Core Security Approach
  - 8.2. Threat Model
  - 8.3. Security Solution Design
  - 8.4. Security Patterns
  - 8.5. Non-Pattern Components & Exceptions
- 9. Reference Architecture

---

# 1. Service Overview

The HSBC Client Portal MVP is a secure, cloud-hosted platform designed to streamline client interactions, mandate onboarding, and reporting workflows across HSBC Life, Private Banking, and internal control teams. The portal will be hosted on Google Cloud Platform (GCP) and integrate with multiple internal systems via APIs and Single Sign-On (SSO).

The portal will serve as a primary, easy-to-use digital interface for HSBC AM users, integrating multiple existing, fragmented services and backend platforms into a single, cohesive web-based application. The service will manage the full technology implementation from foundational architecture, functional and technical analysis to the deployment of an MVP-scoped portal.

## 1.1. Service Description & Purpose

The purpose of the Client Portal is to address the operational inefficiencies and user experience challenges caused by fragmented systems. Data come from various sources that makes quick data retrieval, visualization and analysis a challenge and causes delays. By consolidating key functions, the portal aims to:

- **Enhance User Experience**: Provide a streamlined, intuitive, and single point of access for clients, reducing navigation complexity and the need to switch between multiple applications

- **Improve Operational Efficiency**: Centralize key functions, leading to faster turnaround times for mandate onboarding, reporting, and data retrieval.

- **Ensure Data Consistency and Security**: Establish a centralized system that acts as a single source of truth, ensuring everyone accesses the same accurate information. This is safeguarded by a robust, role-based security model that meticulously controls who can see or edit specific data, drastically reducing the risk of errors and unauthorized access. Each role is granted specific access rights, e.g. a junior employee cannot access sensitive financial reports.

- **Increase Transparency**: Offer users real-time or near-real-time insights into their mandates and KPIs through integrated dashboards, fostering greater trust and engagement.

## 1.2. Service Details

The HSBC Client Portal MVP is a custom-developed cloud-hosted application that will feature a modular architecture. The core technical and functional components to be implemented are as follows:

### Log In and Personas

- A secure **Log-in Page/Authentication Gateway** using HSBC SSO
- This system will define and enforce user permissions, ensuring that users can only view and interact with the data and functionalities specific to their mandates and roles.

**[TO BE CONFIRMED]** Enhanced persona-based access control details:

- **Persona Profiles**: Each user will be assigned a specific persona profile based on their role, mandate access level, and organizational unit
  - **Portfolio Director/Head of Investments**: Full access to all client data, performance metrics, and strategic reports within assigned mandates
  - **Operations Manager/Compliance/Risk Officer**: Access to workflow management, audit trails, compliance reports, and risk dashboards
  - **Client Relations/Institutional Sales**: Access to client interaction history, document repository, and communication tracking
  - **Quant/Data/Research Analyst**: Read-only access to performance data, analytics tools, and research reports
  - **CFO/Finance Director/Budget Controller**: Access to financial reports, fee structures, and budget tracking dashboards
  - **User Admin**: Full administrative access to user provisioning, role assignment, and access control management

- **Granular Access Controls**:
  - Client-level access: Users can only view data for clients/mandates they are explicitly assigned to
  - Feature-level access: Specific modules can be enabled/disabled per user role
  - Action-level access: Different permission levels for viewing, editing, approving, and administering data
  - Time-based access: Support for temporary access grants and access expiration

- **Authentication Flow** (detailed technical specifications required from HSBC):
  - Primary authentication via HSBC DSP Staff OpenAM
  - Secondary/fallback authentication via Microsoft Entra ID (Azure AD)
  - Multi-factor authentication (MFA) requirements and implementation approach
  - Session management policies including idle timeout (30 minutes), concurrent session limits, and forced re-authentication rules

### Core Functional Modules & System Integrations

#### Client Document Inventory

- **Description**: A secure, centralized digital repository for all client-related documents (e.g., reports, statements, contracts, compliance documents).
- **Key Consideration**: Must include features for version control, audit trails, and secure document upload/download.

**[TO BE CONFIRMED]** Seismic Integration Details:

- **System Integration**: Integration with **Seismic** content management platform for enterprise document management
- **Integration Approach**: REST API integration with Seismic for document synchronization and retrieval
- **Key Features**:
  - Bi-directional sync between portal and Seismic repository
  - Content search across Seismic library from within the portal
  - Document metadata synchronization (tags, categories, version history)
  - Secure document preview and download capabilities
  - Access control enforcement aligned with Seismic permissions

- **Technical Specifications Required**:
  - Seismic API endpoints and authentication mechanism
  - Document metadata schema and field mappings
  - Sync frequency and real-time update requirements
  - File size limits and supported document formats
  - Content delivery network (CDN) configuration for document serving

#### Mandate Onboarding Dashboard

- **Description**: A dynamic dashboard that provides visibility into the status of new client mandate onboarding processes.
- **System Integration**: This module will be directly linked to *AMG Appian workflows*. The dashboard will reflect real-time status updates, task completions, and potential bottlenecks from the underlying Appian workflow engine.

#### KPI Management Dashboard

- **Description**: A dashboard for users to view the Key Performance Indicators (KPIs) related to investment mandates.
- **System Integration**: This module will be linked to *Qliksense*. It will pull and visualize performance data (e.g., returns, risk metrics, benchmarks) sourced directly from the Clearwater analytics and data platform.

#### Client Reporting

- **Description**: A module for generating, managing, and distributing standardized and ad-hoc client reports.
- **System Integration**: Like the KPI Dashboard, this module will be linked to *Clearwater*.

**[TO BE CONFIRMED]** Enhanced reporting capabilities and Clearwater integration details:

- **Report Types**:
  - Performance reports (monthly, quarterly, annual)
  - Attribution analysis reports
  - Risk and compliance reports
  - Custom ad-hoc reports with flexible date ranges and metrics

- **Clearwater Integration Specifics**:
  - API endpoints for data extraction
  - Data transformation requirements and business logic
  - Scheduled report generation workflow
  - Report template management and customization options
  - Report distribution methods (email, portal download, scheduled delivery)

#### Fees and Billing **[TO BE CONFIRMED - CRITICAL MISSING MODULE]**

- **Description**: A comprehensive module for managing fees, billing cycles, and financial transactions related to client mandates.

- **Key Features** (to be confirmed with HSBC):
  - Fee calculation engine based on AUM (Assets Under Management) and performance metrics
  - Billing cycle management (monthly, quarterly, annual)
  - Invoice generation and distribution
  - Fee structure configuration (management fees, performance fees, transaction fees)
  - Payment tracking and reconciliation
  - Historical billing records and audit trail
  - Fee schedule management and client-specific fee agreements

- **System Integration** (to be confirmed):
  - Integration with **Clearwater** for AUM data and portfolio valuation
  - Integration with **MS Dynamics CRM** for client billing information
  - Integration with HSBC internal accounting/ERP systems for payment processing
  - PowerAutomate workflow for approval processes

- **User Roles and Access**:
  - CFO/Finance Director: Full access to fee configuration, billing oversight, and financial reporting
  - Operations Manager: Access to billing execution, invoice distribution, and payment tracking
  - Portfolio Director: View-only access to fee structures and billing summaries for their mandates
  - Client Relations: Access to client-facing fee summaries and invoice delivery status

- **Technical Specifications Required**:
  - Fee calculation algorithms and business rules
  - Billing cycle configuration and automation triggers
  - Invoice template design and customization requirements
  - Integration API endpoints for financial systems
  - Reporting requirements (fee analysis, revenue tracking, payment status)
  - Approval workflow and authorization matrix

#### Initial Management Dashboard **[TO BE CONFIRMED - CLARIFICATION NEEDED]**

- **Description**: **[NAMING CLARIFICATION REQUIRED]** The PDF requirements reference an "Initial Management Dashboard" while this document describes a "KPI Management Dashboard". Need to confirm if these are:
  - The same module with different naming, OR
  - Two separate dashboards with distinct purposes

- **If separate modules**, the Initial Management Dashboard may provide:
  - High-level executive summary view across all mandates
  - Real-time operational metrics and SLA tracking
  - Alert management and notification center
  - Quick access links to detailed functional modules
  - System health and integration status monitoring

- **Clarification Required from HSBC**:
  - Scope and purpose of "Initial Management Dashboard" vs "KPI Management Dashboard"
  - Target user personas for each dashboard
  - Key metrics and data sources for each
  - Integration requirements and data refresh frequencies
  - UI/UX specifications and layout preferences

#### Product Development Lifecycles **[TO BE CONFIRMED - SCOPE UNCLEAR]**

- **Description**: **[MODULE DETAILS REQUIRED]** Module for tracking and managing investment product development lifecycles from ideation through launch and ongoing management.

- **Potential Features** (to be confirmed with HSBC):
  - Product idea submission and approval workflow
  - Regulatory approval tracking
  - Product documentation management
  - Launch planning and milestone tracking
  - Post-launch performance monitoring
  - Product lifecycle status tracking (development, active, mature, discontinued)

- **System Integration** (to be confirmed):
  - Integration with **Appian BPM** for workflow orchestration
  - Integration with **IBM BPM** for document management
  - Integration with regulatory systems for compliance tracking
  - PowerAutomate workflow for approval routing

- **Clarification Required from HSBC**:
  - Is this module in scope for MVP or future phase?
  - Detailed functional requirements and user stories
  - Key workflows and approval processes
  - Data model and entity relationships
  - Reporting and analytics requirements
  - Integration points with existing systems

### Implementation Partnership

- **Synthesis**: Acts as the IT Consulting firm and primary stakeholder for this document, providing project oversight, business analysis, and client (HSBC) management.
- **Prive**: Acts as the technology implementation partner, responsible for the technical architecture, development, and deployment of the Client Portal MVP as described.

## 1.3. Design History & Phases

**[TO BE CONFIRMED - FROM EMAIL]**

### Project Phasing

The HSBC Client Portal MVP will be delivered in a phased approach:

#### Phase 1: MVP (Minimum Viable Product)
**Scope:**
- Log In and Personas with SSO integration
- Client Document Inventory (core features)
- Mandate Onboarding Dashboard (read-only with Appian integration)
- KPI Management Dashboard (embedded Qlik Sense)
- Client Reporting (basic templates)

**Timeline:** **[NOTE: Project has not started yet. Timeline will shift based on confirmed project start date]**
- Duration: 16 weeks from project start
- Sprint Structure: 2-week sprints (8 sprints total)
- UAT Phase: 3 weeks
- Deployment Window: Weekend deployment to production

**Deliverables:**
- Functional MVP with core modules
- Technical documentation
- User training materials
- Operations runbooks

#### Phase 2: Enhancement (Future)
**Potential Scope:**
- Fees and Billing module (if confirmed for MVP, timeline adjusts)
- Product Development Lifecycles module (pending scope confirmation)
- Advanced analytics and custom reporting
- Mobile responsive enhancements
- Additional third-party integrations (FactSet full integration)

**Timeline:** **[TO BE DETERMINED]** - Dependent on Phase 1 completion and business priorities

### Sprint Planning Structure **[FROM EMAIL - TO BE CONFIRMED]**

Each 2-week sprint follows this structure:
- **Week 1, Days 1-2**: Sprint planning and story grooming
- **Week 1, Days 3-5**: Development and daily standups
- **Week 2, Days 1-4**: Development, testing, and daily standups
- **Week 2, Day 5**: Sprint demo, retrospective, and next sprint planning

### Key Milestones **[FROM EMAIL - TIMELINE RELATIVE TO PROJECT START]**

**Note:** All dates are placeholders and will be adjusted once project start date is confirmed.

- **Milestone 1**: Infrastructure setup and environment provisioning (Week 2)
- **Milestone 2**: Authentication and RBAC implementation (Week 4)
- **Milestone 3**: First functional module complete - Document Inventory (Week 7)
- **Milestone 4**: All MVP modules integrated (Week 13)
- **Milestone 5**: UAT sign-off (Week 16)
- **Milestone 6**: Production go-live (Week 17)

### Design Evolution

- **Version 0.1** (Current): Initial technical requirements document
- **Version 1.0** (Target): Complete technical specification with HSBC confirmations
- **Version 2.0** (Target): Post-UAT updates and production-ready documentation

---

# 2. Requirements

## 2.1. Users

The target users of the HSBC Client Portal MVP will come from HSBC Life, HSBC Private Banking and Internal Control teams. Below is the initial list of users *(to be confirmed with HSBC)* that will have a specific role-based access to the portal depending on their mandate and nature of work:

- Portfolio Director / Head of Investments
- Operations Manager / Compliance / Risk Officer
- Client Relations / Institutional Sales / Client Servicing
- Quant / Data / Research Analyst
- CFO / Finance Director / Budget Controller
- *User Admin (for managing user access—creation, update, deletion)*

The existing HSBC user credentials will be used during log in and while navigating through the portal by integrating the portal with the HSBC Single Sign On (SSO) mechanism.

## 2.2. User Stories

This HSBC Client Portal MVP is classified as an **Initiative**, in Agile terms, which is broken down into MVP Milestones stated in the project timeline, or **Epics**. Each Epic is further detailed at a **User Story** level to clearly define the tasks that must be completed within one sprint. Some user stories might contain multiple subtasks to capture all essential components of the story and allow different team members to collaborate, if necessary. Below is a high-level diagram of how requirements will be presented, to be consumed by different project teams:

## 2.3. Functional Requirements

**[TO BE CONFIRMED - FROM EMAIL]**

### FR-001: Client Document Inventory

**Priority:** Must Have (MVP)

**Functional Details:**
- **Document Upload**: Support for PDF, DOCX, XLSX, PPTX (max 50MB per file)
- **Document Classification**: Automatic tagging by document type (contract, report, statement, compliance)
- **Version Control**: Automatic versioning with version comparison capability
- **Retention Policy**: **[FROM EMAIL]** 10-year retention for regulatory documents, 5-year for operational documents
- **Search Capabilities**: Full-text search with filters by date, client, document type, tags
- **Access Control**: Document-level permissions based on user role and client access
- **Audit Trail**: Complete history of uploads, downloads, modifications, and access
- **Seismic Integration**: **[TO BE CONFIRMED]** Bi-directional sync with Seismic CMS

**Acceptance Criteria:**
- Users can upload documents in supported formats
- Documents are automatically classified and tagged
- Version history is maintained for all documents
- Users can only access documents for their assigned clients
- All document activities are logged in audit trail
- Search returns results within 2 seconds

---

### FR-002: Mandate Onboarding Dashboard

**Priority:** Must Have (MVP)

**Functional Details:**
- **Real-time Status**: Display current status of all active mandate onboarding workflows
- **Workflow Visualization**: Gantt chart and Kanban board views
- **Task Management**: View assigned tasks, due dates, and completion status
- **SLA Monitoring**: **[FROM EMAIL]** Track onboarding progress against 30-day target SLA
- **Bottleneck Detection**: Highlight tasks exceeding expected duration
- **Notification System**: Email alerts for task assignments, approaching deadlines, and SLA breaches
- **Appian Integration**: Real-time webhook updates from Appian BPM

**Acceptance Criteria:**
- Dashboard displays all active mandates with current status
- Users receive email notifications for assigned tasks
- SLA violations are highlighted in red
- Dashboard updates within 30 seconds of Appian workflow changes
- Users can filter by client, status, and assigned owner

**Performance SLA:** **[FROM EMAIL]** Average mandate onboarding completion time ≤ 30 days

---

### FR-003: KPI Management Dashboard

**Priority:** Must Have (MVP)

**Functional Details:**
- **Performance Metrics**: **[FROM EMAIL]** Display the following KPIs:
  - Total Return (YTD, 1-year, 3-year, 5-year)
  - Sharpe Ratio
  - Alpha (vs benchmark)
  - Beta (vs benchmark)
  - Tracking Error
  - Information Ratio
  - Maximum Drawdown
  - Portfolio Volatility (annualized)

- **Risk Metrics**: Value at Risk (VaR), Expected Shortfall, volatility measures
- **Benchmark Comparison**: Side-by-side comparison with client-specific benchmarks
- **Attribution Analysis**: Performance attribution by asset class, sector, security
- **Qlik Sense Embedding**: Embedded Qlik visualizations with SSO passthrough
- **Data Refresh**: **[FROM EMAIL]** Daily data refresh from Clearwater (overnight batch)
- **Export Options**: Export to PDF, Excel, PowerPoint

**Acceptance Criteria:**
- All specified KPIs are displayed with accurate calculations
- Qlik Sense dashboards load within 3 seconds
- Data is refreshed daily by 6:00 AM HKT
- Users can only view KPIs for their assigned mandates
- Export functions generate reports within 10 seconds

**Data Source:** Clearwater Analytics (daily ETL pipeline)

---

### FR-004: Client Reporting

**Priority:** Must Have (MVP)

**Functional Details:**
- **Report Types**: **[FROM EMAIL]** Performance reports, attribution analysis, risk reports, compliance reports
- **Report Scheduling**: Monthly, quarterly, and annual automatic report generation
- **Report Templates**: Pre-defined templates with HSBC branding
- **Custom Reports**: Ad-hoc report builder with flexible date ranges and metric selection
- **Distribution**: Automated email delivery with secure download links
- **Report History**: Version history and audit trail of all generated reports
- **Format Options**: PDF (primary), Excel, PowerPoint

**Acceptance Criteria:**
- Scheduled reports are generated and distributed automatically
- Ad-hoc reports can be created within 5 minutes
- Reports include accurate data from Clearwater
- Report generation completes within 30 seconds for standard templates
- Users can only generate reports for their assigned clients

---

### FR-005: Fees and Billing **[TO BE CONFIRMED - CRITICAL MISSING MODULE]**

**Priority:** **[CLARIFICATION REQUIRED]** Must Have or Should Have for MVP?

**Functional Details:** **[FROM EMAIL]**
- **Fee Calculation**: **[FROM EMAIL - SPECIFIC FORMULAS PROVIDED]**
  - Management Fee: Calculated as percentage of Average AUM (e.g., 0.50% annually, billed quarterly)
  - Performance Fee: Calculated as percentage of excess return above high-water mark (e.g., 20% of outperformance)
  - Transaction Fee: Per-transaction charges for specific mandate types

- **Billing Cycles**: **[FROM EMAIL]** Monthly, quarterly, or annual billing based on mandate agreement
- **Invoice Generation**: Automated invoice creation with HSBC branding and client-specific details
- **Approval Workflow**: Multi-level approval for invoices exceeding threshold amounts
- **Payment Tracking**: Record payment status, payment date, and reconciliation
- **Fee Schedule Management**: Configure and maintain client-specific fee agreements
- **Historical Records**: Complete billing history with 7-year retention

**Acceptance Criteria:**
- Fee calculations match agreed formulas with 100% accuracy
- Invoices are generated automatically per billing cycle schedule
- Approval workflow routes high-value invoices correctly
- Payment status is updated within 24 hours of payment receipt
- All billing activities are logged in audit trail

**Integration:** Clearwater (AUM data), MS Dynamics CRM (client billing info), HSBC accounting systems

---

### FR-006: User Administration

**Priority:** Must Have (MVP)

**Functional Details:** **[FROM EMAIL]**
- **User Provisioning**: Create, update, and deactivate user accounts
- **Role Assignment**: Assign system roles and client-level access
- **Access Review**: Quarterly access review reports for compliance
- **Automated De-provisioning**: **[FROM EMAIL]** Integration with HR systems for automatic account deactivation upon termination
- **Delegation**: Temporary access delegation during leave/absence
- **Audit Logging**: Complete audit trail of all user administration activities

**Acceptance Criteria:**
- User admins can provision new users within 5 minutes
- Access reviews can be generated for compliance purposes
- Terminated employees lose access within 24 hours
- All administration activities are logged and reportable

---

### FR-007: Notification and Alert System **[FROM EMAIL - TO BE CONFIRMED]**

**Priority:** Should Have (MVP)

**Functional Details:**
- **Email Notifications**: Task assignments, deadline reminders, SLA breach alerts
- **In-App Notifications**: Real-time notifications within portal
- **Notification Preferences**: User-configurable notification settings
- **Escalation Rules**: Automatic escalation for overdue tasks
- **Digest Emails**: Daily summary emails of pending tasks and alerts

**Acceptance Criteria:**
- Notifications are delivered within 5 minutes of triggering event
- Users can customize notification preferences
- Escalation occurs automatically per defined rules
- Digest emails are sent daily at configured time

## 2.4. Non-Functional Requirements

**[TO BE CONFIRMED - FROM EMAIL]**

### NFR-001: Performance Requirements

**Load and Concurrency:**
- **Peak User Load**: **[FROM EMAIL]** Support 200 concurrent users during peak hours (9:00-11:00 HKT, 14:00-16:00 HKT)
- **API Response Time**: 95th percentile response time < 300ms for API calls
- **Dashboard Load Time**: Complete dashboard rendering < 2 seconds
- **Report Generation**: Standard reports generate within 30 seconds; complex reports within 2 minutes
- **Search Response**: Search results returned within 2 seconds
- **Real-time Updates**: WebSocket updates delivered within 500ms

**Throughput:**
- **Document Upload**: Support simultaneous upload of up to 50 documents
- **API Calls**: Handle 1,000 API requests per second (peak)
- **Data Refresh**: Complete Clearwater ETL pipeline within 2-hour window (overnight)

**Load Testing Requirements:** **[FROM EMAIL - TO BE CONFIRMED]**
- **Baseline Test**: 200 concurrent users performing typical workflows
- **Stress Test**: 300 concurrent users (150% of expected peak)
- **Endurance Test**: 24-hour continuous operation with 100 concurrent users
- **Spike Test**: Sudden increase from 50 to 250 users within 5 minutes

**Acceptance Criteria:**
- System maintains < 300ms response time under 200 concurrent user load
- No degradation in performance during 24-hour endurance test
- System recovers gracefully from spike test without errors
- All dashboards load within SLA during peak hours

---

### NFR-002: Scalability Requirements

**Horizontal Scaling:**
- Auto-scaling for web tier: Scale from 3 to 10 instances based on CPU (70% threshold)
- Auto-scaling for API tier: Scale from 5 to 15 instances based on request rate
- Database read replicas: 2 read replicas minimum, scale to 5 under heavy load

**Vertical Scaling:**
- Database instance: Scale from n1-standard-4 to n1-standard-8 if needed
- Redis cache: Scale from 5GB to 20GB based on memory utilization

**Data Volume Projections:** **[FROM EMAIL]**
- **Year 1**: 10,000 documents, 500 mandates, 5,000 reports
- **Year 3**: 50,000 documents, 2,000 mandates, 20,000 reports
- **Year 5**: 150,000 documents, 5,000 mandates, 75,000 reports

---

### NFR-003: Availability and Reliability

**Uptime SLA:**
- **Target Availability**: 99.9% uptime (≤ 43 minutes downtime per month)
- **Planned Maintenance Windows**: Sunday 02:00-06:00 HKT (excluded from SLA calculation)
- **Unplanned Downtime**: < 10 minutes per incident (95th percentile)

**Disaster Recovery:** **[FROM EMAIL - CRITICAL]**
- **RTO (Recovery Time Objective)**: 4 hours maximum
- **RPO (Recovery Point Objective)**: 1 hour maximum (last backup)
- **Multi-Region Failover**: Active-passive setup in secondary GCP region
- **DR Testing**: Quarterly DR drill with full failover test

**Backup Strategy:** **[FROM EMAIL]**
- **Database Backups**: Full backup daily, incremental every 6 hours, transaction logs every 15 minutes
- **Document Storage**: Incremental backup to secondary region daily
- **Configuration Backups**: Version-controlled infrastructure-as-code in Git
- **Backup Retention**: 30 days online, 90 days nearline, 7 years coldline (compliance documents)

---

### NFR-004: Security Requirements

**Authentication:**
- **SSO Response Time**: SSO authentication completes within 3 seconds
- **Token Lifetime**: JWT tokens valid for 8 hours, refresh tokens valid for 30 days
- **Session Timeout**: 30 minutes of inactivity triggers automatic logout
- **Concurrent Sessions**: **[FROM EMAIL - CONFLICT TO CLARIFY]** Email mentions "single session per user" but tech doc doesn't specify. **[CLARIFICATION REQUIRED]**

**Data Security:**
- **Encryption in Transit**: TLS 1.3 minimum (TLS 1.2 acceptable for legacy integrations)
- **Encryption at Rest**: AES-256 encryption for all data stores
- **PII Handling**: **[FROM EMAIL]** PII data masked in logs and non-production environments
- **Data Classification**: **[FROM EMAIL]** Confidential, Internal, Public classification scheme

**Security Testing:** **[FROM EMAIL]**
- **Penetration Testing**: Annual third-party penetration test
- **Vulnerability Scanning**: Weekly automated scans with critical fixes within 48 hours
- **Security Code Review**: Automated SAST/DAST scans in CI/CD pipeline
- **Dependency Scanning**: Daily scans for vulnerable dependencies

---

### NFR-005: Compliance and Audit

**Audit Logging:**
- **Retention Period**: **[FROM EMAIL]** 7 years for all audit logs (HKMA requirement)
- **Log Coverage**: 100% coverage of data access, modifications, and administrative actions
- **Log Integrity**: Tamper-proof logging with cryptographic signatures
- **Log Review**: Monthly audit log review by compliance team

**Regulatory Compliance:** **[FROM EMAIL - SEE SECTION 2.5 FOR DETAILS]**
- HKMA (Hong Kong Monetary Authority) requirements
- GDPR (General Data Protection Regulation)
- HSBC Global Cybersecurity Standards
- SOC 2 Type II compliance target (future)

---

### NFR-006: Usability and Accessibility

**User Experience:**
- **Page Load Time**: < 2 seconds for 90% of page loads
- **Mobile Responsive**: Full functionality on tablets (iPad and Android tablets)
- **Browser Support**: Chrome (latest 2 versions), Edge (latest 2 versions), Safari (latest 2 versions)
- **Accessibility**: WCAG 2.1 AA compliance target

**User Training:** **[FROM EMAIL]**
- **Training Materials**: User guides, video tutorials, and quick reference cards
- **Training Sessions**: 2-hour instructor-led training for each user cohort
- **Support**: Help desk support during business hours (8:00-18:00 HKT)

---

### NFR-007: Maintainability and Supportability

**Code Quality:**
- **Code Coverage**: Minimum 80% unit test coverage
- **Code Review**: All code changes require peer review and approval
- **Documentation**: Inline code documentation and API documentation (Swagger/OpenAPI)
- **Technical Debt**: Quarterly technical debt assessment and remediation planning

**Monitoring and Observability:** **[FROM EMAIL]**
- **Logging**: Centralized logging via Datadog and GCP Cloud Logging
- **Metrics**: Real-time metrics for API performance, error rates, resource utilization
- **Alerting**: Automated alerts for SLA breaches, errors, and anomalies
- **Dashboards**: Operations dashboards for 24/7 monitoring (if required)

**Support Model:** **[FROM EMAIL - TO BE CONFIRMED]**
- **Business Hours Support**: 8:00-18:00 HKT, Monday-Friday (excluding Hong Kong public holidays)
- **Response Time**:
  - Critical (P1): 1 hour response, 4 hour resolution target
  - High (P2): 4 hour response, 1 business day resolution target
  - Medium (P3): 1 business day response, 5 business day resolution
  - Low (P4): 2 business day response, best effort resolution

**[CLARIFICATION REQUIRED]** Email mentions potential 24/7 support requirement - needs confirmation from HSBC

## 2.5. Applicable Standards & Regulations

**[TO BE CONFIRMED - FROM EMAIL]**

### Hong Kong Monetary Authority (HKMA) Requirements

**Applicable Guidelines:**
- **HKMA Guideline on Cybersecurity**: Compliance with cybersecurity controls for financial institutions
- **Technology Risk Management Guidelines**: Adherence to IT risk management framework
- **Outsourcing Guidelines**: GCP hosting arrangement must comply with outsourcing requirements
- **Data Protection Requirements**: Compliance with HKMA data privacy and protection standards

**Specific Requirements:** **[FROM EMAIL]**
- **Audit Trail Retention**: 7-year retention for all transaction and audit logs
- **Business Continuity**: RTO ≤ 4 hours, RPO ≤ 1 hour for critical systems
- **Incident Reporting**: Report security incidents to HKMA within 4 hours of detection
- **Change Management**: Documented change approval process with rollback procedures
- **Access Control**: Multi-factor authentication for privileged access
- **Data Residency**: **[CLARIFICATION REQUIRED]** Email mentions "Hong Kong data residency preferred" - need to confirm if mandatory or preferred

---

### General Data Protection Regulation (GDPR)

**Applicability:**
- Portal may process personal data of EU residents (HSBC clients with EU connections)
- Compliance required for data processing, storage, and cross-border transfers

**Key Requirements:** **[FROM EMAIL]**
- **Data Minimization**: Collect only necessary personal data
- **Purpose Limitation**: Process data only for specified purposes
- **Data Subject Rights**: Support rights of access, rectification, erasure, and portability
- **Privacy by Design**: Embed privacy controls in system design
- **Data Breach Notification**: Report breaches to authorities within 72 hours
- **Data Processing Agreement**: Required with GCP as data processor

**Personal Data Categories:**
- Client names, contact information, identification numbers
- Investment portfolio data, financial transactions
- User access logs and activity data

---

### HSBC Global Standards

**HSBC Cybersecurity Standards:** **[FROM EMAIL]**
- **Authentication**: Multi-factor authentication for all privileged accounts
- **Encryption**: TLS 1.2+ for transit, AES-256 for rest
- **Vulnerability Management**: Quarterly vulnerability assessments, patch critical vulnerabilities within 48 hours
- **Security Monitoring**: 24/7 security monitoring with SIEM integration
- **Access Control**: Principle of least privilege, role-based access control
- **Secure Development**: OWASP Top 10 compliance, security code reviews

**HSBC IT Governance Framework:** **[FROM EMAIL]**
- **Change Advisory Board (CAB)**: All production changes require CAB approval
- **Release Management**: Defined release windows (weekends only for production)
- **Incident Management**: Defined incident response procedures with escalation matrix
- **Problem Management**: Root cause analysis for recurring incidents
- **Service Level Management**: Documented SLAs with monthly reporting

**HSBC Data Classification Policy:** **[FROM EMAIL]**
- **Confidential**: Client personal data, investment portfolios, financial transactions (highest protection)
- **Internal**: Operational data, system configurations, internal reports (moderate protection)
- **Public**: Marketing materials, public-facing content (minimal protection)

---

### Industry Standards and Frameworks

**SOC 2 Type II Compliance (Target for Future):** **[FROM EMAIL - PHASE 2]**
- **Security**: Access controls, encryption, monitoring
- **Availability**: Uptime SLA, DR procedures, redundancy
- **Confidentiality**: Data protection, secure transmission
- **Processing Integrity**: Data validation, error handling
- **Privacy**: Data collection, usage, retention, disclosure practices

**ISO 27001 Alignment (Reference Framework):**
- Information security management system (ISMS) principles
- Risk assessment and treatment processes
- Security controls catalog

**OWASP Top 10 Compliance:**
- Protection against injection attacks, broken authentication, sensitive data exposure
- Security misconfiguration prevention, XSS and CSRF protection
- Regular security testing and vulnerability remediation

---

### Compliance Validation and Audit

**Compliance Testing:** **[FROM EMAIL - TO BE CONFIRMED]**
- **Pre-Production**: Compliance validation before go-live
- **Quarterly Review**: Compliance checklist review every quarter
- **Annual Audit**: Third-party compliance audit annually
- **Continuous Monitoring**: Automated compliance monitoring with alerting

**Documentation Requirements:**
- Security policies and procedures
- Data flow diagrams and data processing inventory
- Risk assessment and mitigation plans
- Incident response and DR procedures
- Audit logs and compliance reports

**Reporting:**
- **Monthly**: Security metrics and KPIs to HSBC IT Security
- **Quarterly**: Compliance status report to HSBC Compliance team
- **Annually**: External audit report and SOC 2 report (future)
- **Ad-hoc**: Incident reports and breach notifications as required

---

# 3. Assumptions, Risks, Issues & Decisions

## 3.1. Assumptions, Constraints & Dependencies

**[TO BE CONFIRMED - FROM EMAIL]**

### Assumptions

**Project Assumptions:**
1. **HSBC will provide timely access** to development, UAT, and production environments including VPN access, network connectivity, and necessary credentials
2. **HSBC stakeholders will be available** for requirements clarification, design reviews, and UAT participation within agreed timeframes
3. **Existing HSBC SSO (OpenAM) is functional** and API documentation is available for integration
4. **Third-party systems** (Appian, Clearwater, Qlik, IBM BPM, MS Dynamics CRM) have stable APIs and support team availability
5. **GCP account and billing** will be set up and accessible to Prive development team within 1 week of project start
6. **HSBC IT Security approval** for cloud hosting on GCP has been or will be obtained before project start
7. **Test data** will be provided by HSBC or can be synthetically generated for UAT
8. **Budget allocation** is sufficient to cover GCP infrastructure costs, third-party licenses, and development resources

**Technical Assumptions:**
1. **Modern browser usage**: Users have Chrome, Edge, or Safari (latest 2 versions)
2. **Network connectivity**: Users have stable internet connection (minimum 5 Mbps)
3. **Single Sign-On**: All users have HSBC SSO credentials
4. **No legacy browser support**: IE11 and older browsers are not supported

---

### Constraints

**Technical Constraints:** **[FROM EMAIL]**
1. **Data Residency**: **[CLARIFICATION REQUIRED]** Email mentions "Hong Kong data residency preferred" - need confirmation if mandatory
   - If mandatory: All data must be stored in GCP Hong Kong region
   - If preferred: Primary region in Hong Kong, DR in alternative APAC region acceptable

2. **Network Access**:
   - All external integrations must go through HSBC WPB Kong API Gateway
   - Direct database connections from external systems not permitted
   - VPN required for Prive/Synthesis team access to HSBC network

3. **Technology Stack**:
   - **Frontend**: Must use React (HSBC preferred framework)
   - **Backend**: Node.js preferred over other languages
   - **Database**: PostgreSQL (HSBC standard)
   - **No Python frameworks** for web layer (internal HSBC IT policy)

4. **Deployment Windows**:
   - **Production deployments**: Weekends only (Saturday 22:00 - Sunday 06:00 HKT)
   - **UAT deployments**: Monday-Thursday only (no Friday deployments)
   - **Blackout periods**: No deployments during month-end, quarter-end, year-end (5-day window)

5. **Release Process**:
   - All production changes require Change Advisory Board (CAB) approval
   - CAB meetings: Every Wednesday at 15:00 HKT
   - Minimum 5 business days lead time for CAB submission

6. **Security Constraints**:
   - No internet-facing APIs without WAF (Web Application Firewall)
   - All API endpoints must use OAuth 2.0 or SAML authentication
   - No storage of passwords or API keys in code repositories
   - Secrets must be stored in GCP Secret Manager or HSBC-approved vault

7. **Cost Constraints**: **[FROM EMAIL - TO BE CONFIRMED]**
   - Monthly GCP budget cap: **[AMOUNT TO BE CONFIRMED WITH HSBC]**
   - Auto-shutdown of non-production environments outside business hours
   - Cost alerts at 80% and 90% of budget threshold

---

### Dependencies

**Internal HSBC Dependencies:**

1. **HSBC IT Infrastructure Team** (CRITICAL)
   - **Deliverables**: VPN access, network firewall rules, API Gateway configuration
   - **SLA**: 2 weeks lead time for network changes
   - **Risk**: Delays in network setup can block integration testing

2. **HSBC Information Security Team** (CRITICAL)
   - **Deliverables**: Security approval for GCP hosting, penetration test coordination, security exception approvals (if needed)
   - **SLA**: 4 weeks for security review and approval
   - **Risk**: Security concerns can delay go-live

3. **HSBC Identity and Access Management Team** (CRITICAL)
   - **Deliverables**: OpenAM integration documentation, service account creation, SSO configuration
   - **SLA**: 1 week for service account provisioning
   - **Risk**: SSO integration issues block user authentication

4. **HSBC Change Advisory Board (CAB)** (HIGH)
   - **Deliverables**: Production change approvals
   - **SLA**: Weekly meetings, 5-day submission lead time
   - **Risk**: Rejected changes delay deployment

5. **HSBC Business Stakeholders** (HIGH)
   - **Deliverables**: Requirements clarification, UAT participation, sign-off
   - **SLA**: 2 business days for requirements clarification responses
   - **Risk**: Unclear requirements lead to rework

---

**External Vendor Dependencies:**

1. **Appian BPM Team** (CRITICAL)
   - **Deliverables**: REST API documentation, webhook endpoints, test environment access, API credentials
   - **Contact**: **[TO BE PROVIDED BY HSBC]**
   - **SLA**: **[TO BE CONFIRMED]**
   - **Risk**: API changes or downtime impact mandate onboarding dashboard

2. **Clearwater Analytics Team** (CRITICAL)
   - **Deliverables**: API documentation, data dictionary, SFTP access for ETL, test data, SSO configuration
   - **Contact**: **[TO BE PROVIDED BY HSBC]**
   - **SLA**: **[TO BE CONFIRMED]**
   - **Risk**: Data quality issues or API changes impact KPI dashboard and reporting

3. **Qlik Sense Team** (HIGH)
   - **Deliverables**: Embedding API documentation, SSO configuration, dashboard URLs, test environment
   - **Contact**: **[TO BE PROVIDED BY HSBC]**
   - **SLA**: **[TO BE CONFIRMED]**
   - **Risk**: Embedding issues impact KPI visualization

4. **IBM BPM Team** (HIGH)
   - **Deliverables**: Document management API, test environment, API credentials
   - **Contact**: **[TO BE PROVIDED BY HSBC]**
   - **SLA**: **[TO BE CONFIRMED]**
   - **Risk**: Integration issues impact document inventory functionality

5. **Microsoft Dynamics CRM Team** (MEDIUM)
   - **Deliverables**: API documentation, client data access, test environment
   - **Contact**: **[TO BE PROVIDED BY HSBC]**
   - **SLA**: **[TO BE CONFIRMED]**
   - **Risk**: Data sync issues impact client information accuracy

6. **Seismic Team** (MEDIUM - IF IN SCOPE)
   - **Deliverables**: API documentation, authentication details, content library access
   - **Contact**: **[TO BE PROVIDED BY HSBC]**
   - **SLA**: **[TO BE CONFIRMED]**
   - **Risk**: **[TO BE CONFIRMED]** - Need to confirm if Seismic is in MVP scope

---

**Technology Platform Dependencies:**

1. **Google Cloud Platform (GCP)** (CRITICAL)
   - **Services**: Compute Engine, GKE, Cloud SQL, Cloud Storage, Cloud Pub/Sub, Cloud Build
   - **SLA**: 99.9% uptime per GCP SLA
   - **Risk**: GCP service outages impact portal availability
   - **Mitigation**: Multi-zone deployment, DR in secondary region

2. **GitHub** (HIGH)
   - **Usage**: Source code repository, CI/CD workflows (GitHub Actions)
   - **SLA**: GitHub uptime SLA
   - **Risk**: GitHub outages impact code deployment
   - **Mitigation**: Local code backups, mirror repository

3. **Datadog** (MEDIUM - IF CONFIRMED)
   - **Usage**: Application monitoring, log aggregation, alerting
   - **SLA**: Datadog service SLA
   - **Risk**: Monitoring gaps during Datadog outages
   - **Mitigation**: GCP Cloud Monitoring as backup

---

### Dependency Management Strategy **[FROM EMAIL - TO BE CONFIRMED]**

**Dependency Tracking:**
- Weekly dependency status review in project status meetings
- Escalation path for blocked dependencies: Synthesis → HSBC Project Sponsor
- Dependency log maintained in project management tool (Jira)

**Risk Mitigation:**
- Early engagement with dependency teams (kickoff + 1 week)
- Buffer time in schedule for dependency delays (20% contingency)
- Alternative approaches identified for high-risk dependencies
- Regular check-ins with vendor contacts (bi-weekly)

---

## 3.2. Risks & Issues

## 3.3. Key Design Decisions & Architecture Principles

## 3.4. Technical Debt & Deviations from Architecture Principles

---

# 4. Business Architecture

## 4.1. Business Context

---

# 5. Application (Logical) Architecture

## 5.1. Logical Application Architecture

## 5.2. Application Technology (Tooling) Viewpoint

**[TO BE CONFIRMED - FROM EMAIL]**

### Frontend Technology Stack

**Core Framework:**
- **React 18.x**: Modern React with hooks, concurrent features, and suspense
- **TypeScript 5.x**: Static typing for improved code quality and developer experience
- **Next.js 14.x**: **[CONFLICT - TO CLARIFY]** Email mentions both React and Next.js; need confirmation if using plain React or Next.js framework
  - If Next.js: Server-side rendering (SSR), API routes, built-in routing
  - If plain React: React Router for client-side routing

**State Management:**
- **Redux Toolkit**: Global state management for complex UI state
- **React Query (TanStack Query)**: Server state management, caching, and data synchronization
- **Context API**: Local state management for simpler components

**UI Component Library:**
- **Material-UI (MUI) v5** OR **Ant Design**: **[CLARIFICATION REQUIRED]** Email doesn't specify; need HSBC preference
- Custom HSBC-branded component library (if available)
- Responsive design with mobile-first approach

**Data Visualization:**
- **Recharts** or **Chart.js**: For custom charts and graphs
- **Qlik Sense Embedded**: For advanced analytics dashboards

**Build and Development Tools:**
- **Vite** or **Webpack 5**: Build tool and bundler
- **ESLint**: Code linting with HSBC-specific rules
- **Prettier**: Code formatting
- **Jest + React Testing Library**: Unit and integration testing
- **Cypress**: End-to-end testing

---

### Backend Technology Stack

**Core Framework:**
- **Node.js 20.x LTS**: JavaScript runtime (latest LTS version)
- **Express.js 4.x**: Web application framework
- **TypeScript 5.x**: Backend code in TypeScript for consistency

**API Layer:**
- **REST API**: Primary API pattern
- **GraphQL** (Optional): **[TO BE CONFIRMED]** If complex data querying needed
- **Swagger/OpenAPI 3.0**: API documentation

**Authentication & Authorization:**
- **Passport.js**: Authentication middleware
- **JWT (jsonwebtoken)**: Token-based authentication
- **SAML Strategy**: For HSBC OpenAM SSO integration
- **OAuth 2.0**: For third-party API authentication

**Validation & Security:**
- **Joi** or **Zod**: Request validation
- **Helmet.js**: HTTP security headers
- **express-rate-limit**: API rate limiting
- **cors**: CORS configuration

**Testing:**
- **Jest**: Unit testing framework
- **Supertest**: API endpoint testing
- **Sinon**: Mocking and stubbing

---

### Database and Data Layer

**Primary Database:**
- **PostgreSQL 15.x**: Relational database on Cloud SQL
- **Connection Pooling**: PgBouncer or native connection pooling

**ORM/Query Builder:**
- **Prisma** OR **TypeORM**: **[CLARIFICATION REQUIRED]** Need to confirm HSBC preference
- **Knex.js**: Alternative query builder

**Caching:**
- **Redis 7.x**: In-memory caching and session storage
- **Cache Strategy**: Cache-aside pattern with TTL-based invalidation

**Database Migration:**
- **Prisma Migrate** OR **Knex Migrations**: Version-controlled schema changes
- **Liquibase** (Alternative): If HSBC has existing tooling

---

### Integration and Messaging

**API Integration:**
- **Axios**: HTTP client for REST API calls
- **Retry Logic**: Exponential backoff with circuit breaker pattern
- **Request/Response Logging**: Structured logging for debugging

**Message Queue:**
- **Google Cloud Pub/Sub**: Event-driven architecture for async workflows
- **Bull** (Optional): Redis-based job queue for background processing

**ETL/Data Pipeline:**
- **Apache Beam SDK**: Data transformation pipelines
- **Google Cloud Dataflow**: Managed Beam runner
- **Node.js Scripts**: Custom ETL scripts for Clearwater integration

**WebSocket:**
- **Socket.IO**: Real-time bi-directional communication for dashboard updates

---

### DevOps and Infrastructure

**Containerization:**
- **Docker**: Container runtime
- **Docker Compose**: Local development environment

**Orchestration:**
- **Google Kubernetes Engine (GKE)**: Container orchestration
- **Kubernetes 1.28+**: K8s cluster management
- **Helm Charts**: K8s application packaging

**CI/CD:**
- **GitHub Actions**: Primary CI/CD pipeline
- **Google Cloud Build**: Alternative/backup CI/CD
- **ArgoCD** (Optional): GitOps-based continuous deployment

**Infrastructure as Code:**
- **Terraform**: GCP infrastructure provisioning
- **Terragrunt** (Optional): Terraform wrapper for DRY configurations

---

### Monitoring and Observability

**Application Monitoring:**
- **Datadog**: **[FROM EMAIL]** Primary monitoring and APM
- **Google Cloud Monitoring**: Backup/supplementary monitoring
- **Custom Dashboards**: Real-time metrics and alerts

**Logging:**
- **Winston** or **Pino**: Structured logging in Node.js
- **Google Cloud Logging (Stackdriver)**: Centralized log aggregation
- **Datadog Logs**: Log analysis and correlation

**Error Tracking:**
- **Sentry** (Optional): Error tracking and crash reporting
- **Custom Error Handler**: Application-specific error tracking

**Distributed Tracing:**
- **OpenTelemetry**: Instrumentation standard
- **Datadog APM** or **Google Cloud Trace**: Trace visualization

---

### Security Tools

**Secret Management:**
- **Google Secret Manager**: Secrets storage
- **HSBC-approved Vault** (Alternative): If HSBC has existing solution

**Security Scanning:**
- **Snyk**: Dependency vulnerability scanning
- **SonarQube**: Static code analysis (SAST)
- **OWASP ZAP**: Dynamic security testing (DAST)
- **Trivy**: Container image scanning

**Authentication:**
- **HSBC OpenAM**: Primary SSO provider
- **Microsoft Entra ID (Azure AD)**: Secondary/backup SSO

---

### Development Tools

**IDE and Extensions:**
- **VS Code**: Recommended IDE
- **ESLint Extension**: Real-time linting
- **Prettier Extension**: Code formatting
- **TypeScript Extension**: Type checking

**Version Control:**
- **Git**: Source control
- **GitHub**: Repository hosting
- **GitHub Enterprise** (if required by HSBC): Enterprise-grade repository

**Project Management:**
- **Jira**: Issue tracking and sprint planning
- **Confluence**: Documentation and knowledge base

**Communication:**
- **Slack** OR **Microsoft Teams**: **[TO BE CONFIRMED]** Team communication
- **Email**: Formal communication with HSBC stakeholders

---

### Third-Party Libraries and Services

**Email Delivery:**
- **SendGrid** OR **HSBC Internal SMTP**: **[TO BE CONFIRMED]**
- **Nodemailer**: Email sending library

**File Processing:**
- **PDFKit** or **Puppeteer**: PDF generation
- **ExcelJS**: Excel file generation
- **JSZip**: File compression

**Date/Time:**
- **date-fns** or **Day.js**: Date manipulation (lightweight alternatives to Moment.js)
- **Luxon**: Advanced date/time with timezone support

**Utilities:**
- **Lodash**: Utility functions
- **UUID**: Unique identifier generation

---

### Version Requirements Summary

| Component | Technology | Version | Notes |
|-----------|-----------|---------|-------|
| **Frontend** | React | 18.x | Core UI framework |
| | TypeScript | 5.x | Type safety |
| | Next.js | 14.x | **[IF CONFIRMED]** |
| **Backend** | Node.js | 20.x LTS | Runtime |
| | Express.js | 4.x | Web framework |
| **Database** | PostgreSQL | 15.x | Primary database |
| | Redis | 7.x | Caching |
| **Infrastructure** | Docker | Latest | Containerization |
| | Kubernetes | 1.28+ | Orchestration |
| | Terraform | 1.5+ | IaC |
| **Monitoring** | Datadog | Current | APM & logging |
| **Security** | Snyk | Current | Vulnerability scanning |

**[CLARIFICATION REQUIRED]** Several technology choices need HSBC confirmation:
1. Next.js vs plain React
2. UI component library (MUI vs Ant Design)
3. ORM choice (Prisma vs TypeORM)
4. Email service (SendGrid vs HSBC SMTP)
5. Communication tool (Slack vs Teams)

## 5.3. Application Architecture Workload

## 5.4. Sequence Flows

**[TO BE CONFIRMED]** Detailed sequence flows required for:

### User Authentication Flow
1. User initiates login via portal login page
2. Portal redirects to HSBC OpenAM SSO
3. User authenticates with credentials (+ MFA if required)
4. OpenAM returns AMToken and redirects to portal callback
5. Portal validates token and requests JWT from authentication service
6. Portal fetches user profile, persona, and access control mappings
7. Portal initializes session with 30-minute idle timeout
8. User is redirected to role-appropriate landing page/dashboard

### Fees and Billing Workflow **[TO BE CONFIRMED]**
1. Scheduled job triggers billing cycle execution (monthly/quarterly)
2. System retrieves AUM data from Clearwater for billing period
3. Fee calculation engine applies fee structure rules for each mandate
4. Draft invoices are generated and stored in database
5. Approval workflow initiated via PowerAutomate (if required)
6. Authorized approver reviews and approves/rejects invoice batch
7. Approved invoices are finalized and distributed via email/portal
8. Payment tracking records are created for reconciliation
9. Integration with HSBC accounting system for payment processing

### Document Management with Seismic **[TO BE CONFIRMED]**
1. User searches for document via portal interface
2. Portal queries local document index and Seismic API simultaneously
3. Results are merged and displayed with source indication
4. User selects document for viewing/download
5. Portal retrieves document from Seismic via secure API call
6. Access control validation performed against user permissions
7. Document is delivered to user with audit log entry created
8. Background sync job updates local cache with document metadata

### Product Lifecycle Workflow **[TO BE CONFIRMED]**
1. Product manager submits new product idea via portal form
2. Appian workflow initiates approval routing
3. Stakeholder reviews and provides feedback/approval
4. Product moves through development stages (ideation → development → regulatory → launch)
5. Documents and milestones tracked in IBM BPM
6. Compliance checkpoints validated against regulatory requirements
7. Launch approval triggers product activation in portfolio management systems
8. Ongoing performance monitoring dashboards are auto-configured

## 5.5. Interfaces

## 5.6. Microservices

## 5.7. Containerization

## 5.8. Non-Functional Architecture

## 5.9. Application Design Patterns & Associated Tooling

## 5.10. Non-Pattern Components & Exceptions

---

# 6. Data Architecture

## 6.1. Data Scope

## 6.2. External Interfaces: Data Sourcing & Egress Design

## 6.3. Data Store Components

## 6.4. Internal Data Flows & Processing

## 6.5. Data Flow Diagram

## 6.6. Database & Storage Design Patterns

## 6.7. Data Model(s) & Data Dictionary

## 6.8. Data Quality & Data Integrity Requirements

## 6.9. Data Consumption Scenarios & Components

## 6.10. Data Entitlements

## 6.11. Test Data Strategy

**[TO BE CONFIRMED - FROM EMAIL]**

### Test Data Requirements by Environment

#### Development Environment (DEV)
**Data Source:** Synthetically generated data

**Volume:**
- 100 client records
- 200 mandate records
- 500 documents
- 50 users

**Characteristics:**
- Completely synthetic (no production data)
- PII values are clearly fake (e.g., "John Doe 001")
- Financial values within realistic ranges but randomly generated
- Data refresh: On-demand, can be reset anytime

**Generation Method:**
- **Faker.js** for synthetic data generation
- Seed-based generation for reproducible test scenarios
- Custom scripts for domain-specific data (KPIs, mandates, fees)

---

#### UAT Environment

**Data Source:** Production data snapshot with anonymization

**Volume:** **[FROM EMAIL]**
- 10-20% of production data volume
- Minimum 50 real client structures (anonymized)
- Full range of mandate types and statuses
- Representative document samples

**Anonymization Requirements:** **[FROM EMAIL]**
- **PII Masking**:
  - Client names: Replaced with fictional names
  - Email addresses: `client_001@test.hsbc.com`
  - Phone numbers: Randomized but valid format
  - ID numbers: Randomized while maintaining format/check digits

- **Financial Data**:
  - Actual AUM values masked (scaled or randomized)
  - Performance returns preserved (for testing calculations)
  - Fee amounts can be actual or anonymized based on HSBC preference **[CLARIFICATION REQUIRED]**

- **Preserved Data**:
  - Mandate structures and workflows
  - Document types and categories
  - Date ranges and temporal patterns
  - Relationships between entities (client-mandate-document)

**Data Refresh Schedule:**
- Weekly refresh from production (automated)
- Full refresh every Sunday at 02:00 HKT
- Incremental updates available on-demand

---

#### Production Environment

**Data Source:** Live production data

**Volume:** Live data, growing over time (see projections in Section 2.4)

**Data Protection:**
- Full encryption at rest and in transit
- 7-year audit log retention
- Role-based access control (RBAC)
- PII handling per GDPR and HKMA requirements

---

### Test Data Generation Process

**Synthetic Data Generation (DEV):**
1. Run data generation scripts with predefined seed values
2. Generate users, clients, mandates, documents in proper relationship hierarchy
3. Populate with realistic but fake values
4. Load into DEV database
5. Verify referential integrity

**Production Data Anonymization (UAT):**
1. Export subset of production data (10-20%) based on criteria:
   - Diverse client types
   - Range of mandate statuses
   - Various document categories
   - All user roles represented

2. Apply anonymization rules:
   - PII fields masked using consistent hashing (same input → same output for referential integrity)
   - Financial data anonymized or scaled
   - Timestamps preserved within acceptable ranges

3. Load anonymized data into UAT database
4. Verify data quality and referential integrity
5. Test critical workflows with anonymized data
6. Document any data quality issues for production team

---

### Test Data Scenarios **[FROM EMAIL - TO BE CONFIRMED]**

**Scenario 1: Happy Path Testing**
- Complete mandate onboarding from start to finish
- Standard KPI dashboard viewing
- Standard report generation
- Normal fee calculation and billing

**Scenario 2: Edge Cases**
- Mandates with unusual structures
- Clients with multiple concurrent mandates
- Documents at maximum file size (50MB)
- Users with complex permission combinations

**Scenario 3: Error Handling**
- Invalid data submissions
- Missing required fields
- Workflow exceptions and rejections
- External integration failures (simulated)

**Scenario 4: Performance Testing**
- 200 concurrent users accessing dashboards
- Bulk document uploads (50 documents simultaneously)
- Large report generation (multi-year historical)
- High-frequency API calls

---

### Test Data Management

**Data Access Control:**
- DEV: Development team has full access
- UAT: Business users have read-only access; test lead has full access
- PROD: No test data in production

**Data Versioning:**
- Test data scripts version-controlled in Git
- Data generation logic documented
- UAT data refresh tracked with version/date

**Data Quality Validation:**
- Automated tests verify test data quality
- Referential integrity checks
- Data completeness checks
- Format validation (dates, IDs, formats)

---

## 6.12. Data Migration Strategy **[NEW SECTION - FROM EMAIL]**

**[TO BE CONFIRMED - FROM EMAIL]**

### Migration Scope

**Historical Data to Migrate:** **[CLARIFICATION REQUIRED]**

1. **User Data**
   - Existing HSBC user accounts from HR/IAM systems
   - User roles and permissions
   - Historical access logs **[IF REQUIRED]**

2. **Client Data**
   - Client master data from MS Dynamics CRM
   - Client relationships and organizational structure
   - Contact information

3. **Mandate Data**
   - Active mandates from existing systems
   - Mandate history and lifecycle status
   - Mandate documents and attachments

4. **Document Inventory**
   - Historical documents from IBM BPM
   - Document metadata (type, category, tags)
   - Document version history **[IF AVAILABLE]**

5. **Performance Data**
   - Historical KPI data from Clearwater (last 3-5 years) **[CLARIFICATION REQUIRED]**
   - Performance attribution history
   - Benchmark data

6. **Fee and Billing History** **[IF FEES MODULE IN MVP]**
   - Historical fee calculations
   - Invoice records
   - Payment history

**Data NOT to Migrate:**
- Transient/temporary data
- System logs older than 7 years
- Deprecated or archived data with no business value

---

### Migration Approach

**Strategy:** Phased migration with validation gates

#### Phase 1: Reference Data (Week 1-2 before go-live)
**Data:**
- User accounts and roles
- Client master data
- Organizational hierarchies

**Method:**
- Extract from source systems via APIs or database export
- Transform to portal data model
- Load into DEV for validation
- Load into UAT for business validation
- Load into PROD 1 week before go-live

---

#### Phase 2: Transactional Data (Week before go-live)
**Data:**
- Active mandates
- Recent documents (last 2 years)
- Recent performance data (last 1-2 years)

**Method:**
- Extract with cutoff date
- Transform and enrich
- Load into UAT for validation
- Incremental load into PROD

---

#### Phase 3: Historical Data (After go-live)
**Data:**
- Older documents (>2 years)
- Historical performance data (>2 years)
- Archived mandates

**Method:**
- Background migration after go-live
- Low-priority batch processing
- No impact on live users

---

### Migration Tools and Technology

**ETL Pipeline:** **[FROM EMAIL]**
- **Apache Beam**: Data transformation framework
- **Google Cloud Dataflow**: Managed execution
- **Custom Node.js Scripts**: Source-specific extraction logic

**Data Validation:**
- Row count reconciliation
- Data quality checks (completeness, accuracy)
- Referential integrity validation
- Sample data verification by business users

**Rollback Plan:**
- Pre-migration database backup
- Ability to revert to pre-migration state
- Migration scripts are idempotent (can re-run safely)

---

### Migration Timeline **[RELATIVE TO GO-LIVE]**

**Go-live - 4 weeks:**
- Finalize migration scripts and test in DEV
- Create detailed migration runbook

**Go-live - 2 weeks:**
- Execute migration to UAT
- Business validation of migrated data
- Fix any data quality issues

**Go-live - 1 week:**
- Final data extract from source systems
- Execute migration to PROD
- Validation and smoke testing

**Go-live:**
- Portal activated with migrated data
- Monitoring for data-related issues
- Support team on standby

**Post go-live (Weeks 1-4):**
- Historical data migration (background)
- User feedback on data accuracy
- Data reconciliation reports

---

### Data Quality and Validation

**Pre-Migration Validation:**
1. Source data quality assessment
2. Identify and document data quality issues
3. Data cleansing rules defined
4. Test migration on subset of data

**Post-Migration Validation:**
1. Row count reconciliation (source vs target)
2. Data completeness checks (required fields populated)
3. Referential integrity validation (foreign keys valid)
4. Sample data inspection by business users
5. Comparison of calculated values (e.g., KPIs) against source systems

**Acceptance Criteria:**
- 100% of in-scope data migrated successfully
- <1% data quality issues
- Zero critical data integrity violations
- Business sign-off on migrated data

---

### Cutover Strategy **[FROM EMAIL - TO BE CONFIRMED]**

**Cutover Plan:**
1. **T-7 days**: Final data export from source systems (cutoff date)
2. **T-5 days**: Data migration to PROD executed
3. **T-3 days**: Data validation and UAT sign-off
4. **T-0**: Portal go-live
5. **T+0**: Source systems remain operational (read-only) for reference
6. **T+30 days**: Source systems decommissioned (if applicable) **[CLARIFICATION REQUIRED]**

**Parallel Run:** **[CLARIFICATION REQUIRED]**
- Need to confirm if parallel run period required
- If yes: Portal and legacy systems run side-by-side for validation period (e.g., 2-4 weeks)

---

### Risks and Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Data quality issues in source | High | Pre-migration data quality assessment; cleansing rules |
| Migration script failures | High | Extensive testing in DEV/UAT; idempotent scripts; rollback plan |
| Extended migration time | Medium | Phased approach; historical data migrated post-go-live |
| Data loss during migration | Critical | Multiple backups; validation checkpoints; dry-run migrations |
| Business validation delays | Medium | Early engagement; clear acceptance criteria; dedicated UAT time |

---

# 7. Infrastructure (Physical) Architecture

## 7.1. Technology Selection

## 7.2. Environments & Hosting

**[TO BE CONFIRMED - FROM EMAIL]**

### Environment Strategy

The HSBC Client Portal will maintain four distinct environments to support the complete software development lifecycle:

#### 1. Development Environment (DEV)

**Purpose:** Active development and feature integration

**Infrastructure:** **[FROM EMAIL]**
- **GCP Project**: `hsbc-portal-dev`
- **Region**: Hong Kong (`asia-east2`)
- **Compute**: 2 x n1-standard-2 instances (web/API tier)
- **Database**: Cloud SQL PostgreSQL (db-n1-standard-1, single instance)
- **Redis**: 2GB Memorystore instance
- **Auto-shutdown**: Enabled (weekdays 20:00-08:00 HKT, weekends OFF)

**Access:**
- Prive/Synthesis development team via VPN
- HSBC technical team via internal network
- Public internet access: **BLOCKED**

**Data:**
- Synthetic test data only
- No production or production-like data
- PII data masked

**Deployment:**
- Continuous deployment from `develop` branch
- Automated via GitHub Actions on every merge
- No manual approval required

---

#### 2. UAT Environment (User Acceptance Testing)

**Purpose:** User acceptance testing, client demos, and pre-production validation

**Infrastructure:** **[FROM EMAIL]**
- **GCP Project**: `hsbc-portal-uat`
- **Region**: Hong Kong (`asia-east2`)
- **Compute**: 3 x n1-standard-4 instances (load balanced)
- **Database**: Cloud SQL PostgreSQL (db-n1-standard-2, with 1 read replica)
- **Redis**: 5GB Memorystore instance
- **Auto-shutdown**: Enabled (weekends only)

**Access:**
- HSBC business users (Portfolio Directors, Operations, etc.)
- Prive/Synthesis team via VPN
- Public internet access: **RESTRICTED** (HSBC IP whitelist only)

**Data:**
- Production-like test data (anonymized)
- Subset of production data volume (~10-20%)
- Refreshed weekly from production (with anonymization)

**Deployment:**
- Scheduled deployments: Monday-Thursday only (no Friday deployments)
- Deployment window: 18:00-20:00 HKT
- Requires approval from Test Lead before deployment
- Automated via GitHub Actions from `uat` branch

---

#### 3. Pre-Production Environment (PREPROD) **[OPTIONAL - TO BE CONFIRMED]**

**Purpose:** Final validation before production release, performance testing, and DR drills

**Infrastructure:** **[FROM EMAIL - IF CONFIRMED]**
- **GCP Project**: `hsbc-portal-preprod`
- **Region**: Hong Kong (`asia-east2`)
- **Compute**: Production-equivalent sizing
- **Database**: Cloud SQL PostgreSQL (production-equivalent with read replicas)
- **Redis**: Production-equivalent

**Access:**
- HSBC technical team and release managers only
- Prive/Synthesis leads (read-only access)
- Public internet access: **BLOCKED**

**Data:**
- Production data snapshot (anonymized PII)
- Full production data volume

**Deployment:**
- Manual deployment only
- Requires CAB approval
- Used for final release validation before production

**[CLARIFICATION REQUIRED]** Need to confirm if PREPROD environment is required or if UAT is sufficient

---

#### 4. Production Environment (PROD)

**Purpose:** Live production system serving end users

**Infrastructure:** **[FROM EMAIL]**
- **GCP Project**: `hsbc-portal-prod`
- **Primary Region**: Hong Kong (`asia-east2`)
- **DR Region**: **[CLARIFICATION REQUIRED]** Singapore (`asia-southeast1`) or Taiwan (`asia-east1`)?
- **Compute**:
  - Web tier: 5-10 auto-scaling instances (n1-standard-4)
  - API tier: 5-15 auto-scaling instances (n1-standard-4)
- **Database**:
  - Cloud SQL PostgreSQL (db-n1-standard-8)
  - 2 read replicas in primary region
  - 1 cross-region replica in DR region
- **Redis**: 20GB Memorystore instance (high availability)
- **CDN**: Cloud CDN for static assets
- **WAF**: Cloud Armor for DDoS protection and security rules

**Access:**
- HSBC end users (200 concurrent users peak)
- Public internet via HSBC corporate network
- Direct VPN access for administrators only

**Data:**
- Live production data
- Full data encryption at rest and in transit
- 7-year audit log retention

**Deployment:**
- Weekend deployments only: Saturday 22:00 - Sunday 06:00 HKT
- Requires CAB approval (5 business days lead time)
- Blue-green deployment strategy with automated rollback
- Deployment blackout periods: Month-end ±2 days, quarter-end ±5 days, year-end ±5 days

---

### Network Architecture **[FROM EMAIL - TO BE CONFIRMED]**

**Connectivity:**
- **HSBC Corporate Network → Environments**: Dedicated VPN tunnel or Cloud Interconnect
- **Prive/Synthesis Team → Environments**: VPN access via HSBC-provided credentials
- **External Vendors → Production**: Via HSBC WPB Kong API Gateway only

**Firewall Rules:**
- DEV: Allow from Prive/Synthesis VPN IPs only
- UAT: Allow from HSBC corporate network + Prive/Synthesis VPN
- PROD: Allow from HSBC corporate network only; admin access via VPN only

**DNS:**
- **DEV**: `dev-portal.hsbc-internal.net` (internal DNS)
- **UAT**: `uat-portal.hsbc-internal.net` (internal DNS)
- **PROD**: `portal.hsbc.com.hk` **[EXAMPLE - ACTUAL DOMAIN TBC]**

---

### Environment Parity

**Configuration Management:**
- Environment-specific variables stored in GCP Secret Manager
- Infrastructure as Code (Terraform) ensures consistent provisioning
- Environment differences documented and version-controlled

**Parity Goals:**
- UAT should be >90% similar to PROD (sizing can be smaller)
- DEV can be significantly smaller for cost optimization
- All environments use same codebase and Docker images

---

### Access Control Matrix

| Environment | Development Team | HSBC IT Team | Business Users | Public Internet |
|-------------|-----------------|--------------|----------------|-----------------|
| **DEV** | Full access (VPN) | Read-only | No access | Blocked |
| **UAT** | Full access (VPN) | Read-only | UAT participants | Blocked (IP whitelist) |
| **PREPROD** | Read-only | Full access | No access | Blocked |
| **PROD** | Emergency only | Admin access | Full access | Via corporate network |

---

### Cost Optimization **[FROM EMAIL]**

**Auto-Shutdown Schedule:**
- **DEV**: Weekdays 20:00-08:00 HKT, full weekend shutdown
- **UAT**: Weekend shutdown only
- **PROD**: No auto-shutdown (24/7 availability)

**Estimated Monthly Costs:** **[TO BE CONFIRMED WITH HSBC]**
- **DEV**: $500-800 USD/month
- **UAT**: $1,500-2,000 USD/month
- **PROD**: $5,000-8,000 USD/month (depends on usage)
- **Total**: ~$7,000-10,000 USD/month

**Cost Monitoring:**
- Budget alerts at 80% and 90% thresholds
- Monthly cost reports to HSBC finance team
- Resource tagging for cost allocation by module/team

## 7.3. Infrastructure Solution Design

## 7.4. Capability Analysis

## 7.5. Scalability

## 7.6. Availability & Recovery

## 7.7. Operations

## 7.8. Deployment

**[TO BE CONFIRMED - FROM EMAIL]**

### Deployment Strategy

**Deployment Model:** Blue-Green Deployment with automated rollback capability

---

### CI/CD Pipeline

**Source Control:**
- **Repository**: GitHub (or GitHub Enterprise if required by HSBC)
- **Branching Strategy**: GitFlow
  - `main`: Production-ready code
  - `develop`: Integration branch for features
  - `feature/*`: Feature branches
  - `hotfix/*`: Emergency production fixes
  - `release/*`: Release preparation branches

**Build Pipeline (GitHub Actions):** **[FROM EMAIL]**

1. **Code Quality Checks**
   - ESLint linting (frontend + backend)
   - Prettier formatting validation
   - TypeScript type checking
   - SonarQube code quality scan (quality gate must pass)

2. **Security Scans**
   - Snyk dependency vulnerability scan (block on high/critical vulnerabilities)
   - Trivy container image scan
   - SAST scan for code vulnerabilities
   - License compliance check

3. **Automated Testing**
   - Unit tests (Jest) - minimum 80% coverage required
   - Integration tests (Supertest for APIs)
   - Contract tests for external API integrations
   - Frontend component tests (React Testing Library)

4. **Build Artifacts**
   - Docker image build for frontend (React app)
   - Docker image build for backend (Node.js API)
   - Push images to Google Artifact Registry
   - Tag images with git commit SHA and semantic version

5. **Deployment**
   - Deploy to target environment (DEV/UAT/PROD)
   - Run smoke tests post-deployment
   - Send notification to Slack/Teams channel

**Pipeline Execution Times:** **[FROM EMAIL - TO BE CONFIRMED]**
- Full pipeline: 15-20 minutes
- Fast pipeline (skip some tests): 8-10 minutes

---

### Deployment Environments and Triggers

#### Development (DEV)
- **Trigger**: Automatic on merge to `develop` branch
- **Approval**: None required
- **Rollback**: Manual via pipeline re-run with previous commit

#### UAT
- **Trigger**: Manual via GitHub Actions workflow
- **Approval**: Test Lead approval required
- **Schedule**: Monday-Thursday, 18:00-20:00 HKT only (no Friday deployments)
- **Rollback**: Manual via pipeline re-run with previous commit

#### Production (PROD)
- **Trigger**: Manual via GitHub Actions workflow after CAB approval
- **Approval Required:**
  1. Change Advisory Board (CAB) approval (submitted 5 business days before)
  2. HSBC Release Manager sign-off
  3. Prive Technical Lead sign-off
- **Deployment Window**: Saturday 22:00 - Sunday 06:00 HKT only
- **Blackout Periods**: Month-end ±2 days, quarter-end ±5 days, year-end ±5 days
- **Rollback**: Automated rollback on health check failure; manual rollback available

---

### Change Advisory Board (CAB) Process **[FROM EMAIL]**

**CAB Meeting Schedule:**
- Weekly meetings: Every Wednesday at 15:00 HKT
- Emergency CAB: As needed for critical hotfixes (4-hour turnaround)

**CAB Submission Requirements:**
1. **Change Request Form** (5 business days before meeting)
   - Change description and business justification
   - Technical implementation details
   - Testing evidence (UAT sign-off)
   - Risk assessment and mitigation plan
   - Rollback procedure
   - Impact analysis (systems affected, downtime required)

2. **Supporting Documentation**
   - Release notes
   - Test results and UAT sign-off
   - Deployment runbook
   - Rollback runbook

**CAB Decision:**
- **Approved**: Proceed with deployment in assigned window
- **Conditionally Approved**: Address conditions before deployment
- **Rejected**: Rework and resubmit
- **Deferred**: Postpone to future release

---

### Deployment Procedure (Production)

**Pre-Deployment (T-24 hours):**
1. Final code freeze on `release/*` branch
2. Create release tag (e.g., `v1.2.0`)
3. Build and tag Docker images with release version
4. Run full regression test suite in UAT
5. Backup production database (full backup)
6. Send deployment notification to stakeholders

**Deployment Execution (Deployment Window):**

**Step 1: Pre-Deployment Health Check (T+0)**
- Verify all production services are healthy
- Check database replication lag (<30 seconds)
- Verify monitoring and alerting are functional

**Step 2: Blue-Green Deployment (T+10 min)**
- Deploy new version to "Green" environment (inactive production cluster)
- Wait for Kubernetes pods to become ready
- Run automated smoke tests against Green environment

**Step 3: Database Migration (T+20 min)**
- Execute database migrations (if any)
- Migrations must be backward-compatible with Blue environment
- Verify migration success and data integrity

**Step 4: Traffic Cutover (T+30 min)**
- Switch 10% of traffic to Green environment (canary deployment)
- Monitor error rates, latency, and business metrics for 15 minutes
- If metrics are healthy, switch 50% of traffic
- Monitor for 15 minutes
- If metrics are healthy, switch 100% of traffic to Green

**Step 5: Post-Deployment Validation (T+60 min)**
- Run full smoke test suite
- Verify critical user flows (login, dashboard load, report generation)
- Check integration health with external systems (Appian, Clearwater, Qlik)
- Monitor logs and error rates

**Step 6: Decommission Blue Environment (T+120 min)**
- If all validations pass, decommission Blue environment
- Keep Blue environment on standby for 24 hours before full shutdown

**Post-Deployment (T+24 hours):**
- Send deployment success notification
- Update documentation and runbooks
- Schedule post-deployment review meeting

---

### Rollback Procedures

**Automated Rollback Triggers:**
- HTTP 5xx error rate > 5% for 5 minutes
- API latency p95 > 1 second for 5 minutes
- Health check failures on >50% of pods
- Critical integration failures (Appian, Clearwater, OpenAM)

**Automated Rollback Process:**
1. Alert sent to on-call engineer and deployment channel
2. Traffic automatically switched back to Blue environment
3. Green environment scaled down
4. Incident created in incident management system
5. Root cause analysis required before next deployment attempt

**Manual Rollback:**
- Deployment lead can trigger manual rollback at any time during deployment window
- Same process as automated rollback but initiated manually
- Rollback decision must be documented with justification

---

### Hotfix Process **[FROM EMAIL]**

**Criteria for Hotfix:**
- Production incident with severity P1 (critical) or P2 (high)
- Security vulnerability requiring immediate patch
- Data integrity issue

**Hotfix Deployment Process:**
1. Create `hotfix/*` branch from `main`
2. Implement fix with unit tests
3. Emergency CAB approval (4-hour turnaround)
4. Deploy to UAT for smoke testing (30-60 minutes)
5. Deploy to Production outside regular deployment window (if approved)
6. Merge hotfix to `main` and `develop` branches

---

### Deployment Notifications **[FROM EMAIL - TO BE CONFIRMED]**

**Notification Channels:**
- **Slack/Teams**: Real-time deployment status updates
- **Email**: Formal deployment notifications to stakeholders
- **Jira**: Automated ticket updates with deployment status

**Notification Recipients:**
- HSBC Project Sponsor
- HSBC Release Manager
- HSBC Business Stakeholders
- Prive/Synthesis Technical Lead
- DevOps Team

**Notification Timeline:**
- **T-48 hours**: Deployment scheduled notification
- **T-24 hours**: Deployment confirmation and final go/no-go
- **T-0**: Deployment start notification
- **T+60 min**: Deployment success/failure notification
- **T+24 hours**: Post-deployment summary report

---

### Deployment Metrics and KPIs **[FROM EMAIL - TO BE CONFIRMED]**

**Target Metrics:**
- **Deployment Frequency**: Bi-weekly to production (every 2 weeks)
- **Lead Time**: <5 days from code commit to production
- **Deployment Success Rate**: >95%
- **Mean Time to Rollback (MTTR)**: <10 minutes
- **Change Failure Rate**: <5%

**Monitoring:**
- Deployment dashboard with real-time status
- Monthly deployment report to stakeholders
- Continuous improvement based on metrics

## 7.9. Cloud Services & Configuration

## 7.10. Cloud Exit Plan

## 7.11. Infrastructure Patterns

## 7.12. Non-Pattern Components & Exceptions

---

# 8. Security Architecture

## 8.1. Core Security Approach

## 8.2. Threat Model

## 8.3. Security Solution Design

## 8.4. Security Patterns

## 8.5. Non-Pattern Components & Exceptions

---

# 9. Reference Architecture

---

# Detailed Technical Specifications

## Security Requirements

### Identity & Access Management

- **SSO Integration**:
  - Authentication via HSBC DSP Staff OpenAM
  - WebAgent profile enforcement
  - Token-based access using AMToken and JWT
  - Idle session timeout: 30 minutes

- **Federated Identity**:
  - Integration with Entra ID (Azure AD) and HSBC Identity Bridge
  - Automated provisioning and de-provisioning

- **Role-Based Access Control (RBAC)**:
  - Roles: Viewer, Approver, Operations, Admin
  - Access scoped to client, mandate, and document levels
  - RBAC enforced via dedicated microservices

### Data Protection

- **Encryption**:
  - TLS 1.2+ for data in transit
  - GCP-native encryption at rest with optional CMKs

- **Audit & Monitoring**:
  - Stackdriver logging
  - Integration with HSBC SIEM for threat detection

- **Compliance**:
  - Adherence to HKMA, GDPR, and HSBC cybersecurity policies
  - Cybersecurity review for all external integrations

---

## API Integrations

### Gateway & Authentication

- **API Gateway**: WPB Kong Gateway
- **Authentication Standards**: OAuth2, SAMLv2, OpenID Connect
- **DSP Providers**: WPB DSP (eB2B), CMB DSP (iB2B)
- **Token Lifecycle**: Managed by HSBC CSP

### Integration Matrix

| System | Functionality | Integration Type |
|--------|--------------|------------------|
| Appian | Mandate onboarding workflows | REST API |
| IBM BPM | Document inventory management | REST API |
| Clearwater | Client reporting, performance data, fee calculations | SSO + API |
| Factset | Performance & attribution | API |
| MS Dynamics CRM | Client interaction tracking, billing information | API |
| Qlik Sense | KPI dashboards | Embedded BI |
| **Seismic** **[TO BE CONFIRMED]** | Document management and content delivery | REST API |
| **PowerAutomate** **[TO BE CONFIRMED]** | Workflow automation for fees and product lifecycle | Workflow orchestration |

**[TO BE CONFIRMED]** Detailed integration specifications required from HSBC:

- **API Endpoints**: Specific REST API endpoints for each integration
- **Authentication Methods**: OAuth 2.0 tokens, API keys, certificate-based authentication
- **Data Exchange Formats**: JSON/XML schemas, field mappings, transformation requirements
- **Error Handling**: Retry logic, circuit breaker patterns, fallback mechanisms
- **Rate Limiting**: API call quotas, throttling policies, batch processing requirements
- **Real-time vs Batch**: Synchronous API calls vs asynchronous batch processing
- **Webhook Support**: Event-driven updates from external systems
- **Data Synchronization**: Sync frequencies, conflict resolution, data consistency requirements

---

## Cloud Infrastructure (GCP)

### Architecture Overview

| Layer | GCP Service | Purpose |
|-------|------------|---------|
| Compute | Compute Engine | Backend services |
| Containerization | GKE / Cloud Run | Stateless API hosting |
| Database | CloudSQL (PostgreSQL) | Structured data storage |
| Storage | Cloud Storage | Document and report storage |
| ETL | Apache Beam / Dataflow | Data transformation pipelines |
| Messaging | Cloud Pub/Sub | Event-driven workflows |
| Visualization | Looker Studio / Qlik | Dashboards and analytics |

### DevOps & Reliability

- CI/CD via Cloud Build
- Artifact Registry for deployment artifacts
- Cloud DNS, Load Balancing, and Armor for traffic and security
- Multi-zone deployment with failover and disaster recovery

---

## Data Architecture

### Core Entities

- **USER**: Authenticated portal users
- **CLIENT**: Institutional clients
- **DOCUMENT**: Uploaded files and reports
- **MANDATE**: Onboarding workflows
- **REPORT**: Generated insights
- **ORGANIZATION**: HSBC business units

**[TO BE CONFIRMED]** Additional entities for new modules:

- **FEE_STRUCTURE**: Fee calculation rules and client-specific fee agreements
- **INVOICE**: Generated billing documents and payment records
- **BILLING_CYCLE**: Recurring billing schedules and execution tracking
- **PRODUCT**: Investment product definitions and lifecycle status
- **PRODUCT_MILESTONE**: Development and launch milestone tracking
- **PERSONA**: User role profiles with granular permission sets
- **ACCESS_CONTROL**: Client/mandate level access assignments

**[TO BE CONFIRMED]** Database schema specifications required:

- Entity relationship diagrams (ERDs)
- Table definitions with field types and constraints
- Primary and foreign key relationships
- Indexing strategy for performance optimization
- Data retention and archival policies
- Audit table requirements for compliance tracking

### Governance & Quality

- RBAC enforced at API and DB layers
- Schema validation and referential integrity
- Audit trails for all CRUD operations
- Data quality metrics: completeness, accuracy, timeliness, consistency

---

## Non-Functional Requirements

- **Performance**:
  - API response time <300ms for 95% of requests
  - UI load time <2 seconds for dashboards

- **Scalability**:
  - Auto-scaling via GKE and Managed Instance Groups
  - Stateless architecture for horizontal scaling

- **Availability**:
  - SLA target: 99.9% uptime
  - Multi-zone deployment with active failover

- **Compliance**:
  - Cybersecurity review for all external integrations
  - Full alignment with HSBC IT governance

---

## System Diagrams

### System Architecture Diagram

**Components**:
- Frontend (Cloud Run)
- Backend (Compute Engine / GKE)
- API Gateway (Kong)
- Identity Provider (OpenAM / Entra ID)
- External Systems (Appian, Clearwater, etc.)

### Data Flow Diagram

**Example Flow**:
- User login → SSO → Token issuance
- Mandate creation → Appian → Document upload → IBM BPM
- Report generation → Clearwater → Qlik Sense dashboard

### RBAC Matrix

| Role | View | Approve | Upload | Admin |
|------|------|---------|--------|-------|
| Viewer | ✅ | ❌ | ❌ | ❌ |
| Approver | ✅ | ✅ | ❌ | ❌ |
| Operations | ✅ | ✅ | ✅ | ❌ |
| Admin | ✅ | ✅ | ✅ | ✅ |

---

*End of Document*