---
# Jira/Confluence Metadata
confluence:
  space: HSBCREQ
  parent: Business Requirements
  labels: [requirement, business, client-portal]

jira:
  project: HSBC
  issue_type: Epic
  components: [Requirements]
  labels: [requirement, business, portal]
  custom_fields:
    deliverable: "D1.0"
    work_package: "WP1"

# Document Metadata
title: "Requirement: Unified Client Portal for HSBC Asset Management"
status: approved
version: 2.0
author: Product Team
created: 2025-08-15
last_updated: 2025-09-20
reviewers: [Business Owner, Product Manager, Technical Lead, Compliance Officer]
related_docs:
  - specifications/features/client-document-inventory
  - specifications/features/mandate-onboarding-dashboard
  - specifications/architecture/system-overview
---

# Requirement: Unified Client Portal for HSBC Asset Management

## Executive Summary

HSBC Asset Management requires a unified, secure, cloud-hosted client portal to consolidate fragmented systems and streamline interactions for HSBC Life, Private Banking, and internal control teams. The portal will centralize client documentation, mandate onboarding workflows, KPI dashboards, and client reporting into a single, intuitive web application, improving operational efficiency and user experience.

**Priority:** High
**Status:** Approved
**Target Delivery:** Q4 2025 (MVP)

---

## Problem Statement

### Current Situation

HSBC Asset Management currently operates with multiple disconnected systems across various business units, creating significant operational challenges:

**Fragmented Data Sources:**
- Client documents scattered across network drives, SharePoint sites, and individual desktops
- Mandate information stored in Appian workflows, Excel spreadsheets, and email threads
- Performance data accessed through multiple systems (Clearwater, Qlik, internal databases)
- No single source of truth for client information

**Operational Inefficiencies:**
- Average 5-10 minutes to locate a specific client document
- Manual data entry across multiple systems increases error risk
- Duplicate information across systems leads to inconsistencies
- Difficult to track document versions and audit trails

**User Experience Challenges:**
- Users must navigate 4-6 different applications to complete routine tasks
- Different authentication systems for different platforms
- Inconsistent user interfaces and workflows
- Mobile access limited or non-existent

**Compliance and Security Concerns:**
- Inconsistent access controls across systems
- Limited audit trails for document access
- Difficulty demonstrating compliance during regulatory reviews
- Data residency concerns with some legacy systems

**Key Pain Points:**
- **Portfolio Managers:** Spend 2-3 hours daily switching between systems to gather client information
- **Compliance Officers:** Cannot efficiently track document access and changes for audit purposes
- **Client Servicing:** Delayed responses to client inquiries due to information retrieval challenges
- **Operations:** Manual reconciliation of data across systems prone to errors

### Desired Outcome

A unified client portal that provides:

**Single Point of Access:**
- One application to access all client-related functions
- Single Sign-On (SSO) with HSBC credentials
- Consistent user interface across all modules
- Mobile-responsive design for tablet and smartphone access

**Centralized Information:**
- All client documents in one secure repository
- Real-time mandate status visibility
- Consolidated KPI dashboards
- Integrated reporting capabilities

**Improved Efficiency:**
- Document retrieval in < 30 seconds (down from 5+ minutes)
- Automated workflows reduce manual data entry by 70%
- Real-time data synchronization eliminates reconciliation tasks
- Self-service capabilities reduce support requests by 50%

**Enhanced Security and Compliance:**
- Centralized access control with role-based permissions
- Complete audit trails for all data access and modifications
- Automated compliance reporting
- Data encryption and secure storage meeting HKMA standards

**Expected Benefits:**
- **Time Savings:** 10-15 hours per user per week from reduced system switching
- **Error Reduction:** 80% reduction in data entry errors through automation
- **Client Satisfaction:** Faster response times and better service quality
- **Compliance:** 100% audit trail coverage, automated compliance reporting
- **Cost Savings:** $500K annually in operational efficiency gains

### Business Impact

**If we solve this:**
- Portfolio managers reclaim 10-15 hours/week for higher-value activities
- Client inquiry response time reduced from 2-4 hours to < 30 minutes
- Compliance audit preparation time reduced from 2 weeks to 2 days
- Client satisfaction scores increase by 25%
- Operational costs reduced by $500K annually

**If we don't solve this:**
- Continued inefficiency drains 30% of staff productivity
- Risk of compliance violations and regulatory penalties
- Client dissatisfaction may lead to mandate losses
- Competitive disadvantage as competitors modernize
- Increased operational risk from data inconsistencies

---

## Stakeholders

### Primary Stakeholders

| Stakeholder | Role | Interest | Influence |
|-------------|------|----------|-----------|
| Head of Operations | Sponsor | System efficiency and cost reduction | High |
| IT Director | Technical Sponsor | Technology strategy and architecture | High |
| Portfolio Directors | End Users | Daily efficiency and data access | High |
| Compliance Team | Regulators | Audit trails and compliance | High |
| Client Servicing | End Users | Client interaction efficiency | Medium |
| Finance Team | Budget Owner | Project costs and ROI | Medium |
| External Auditors | Validators | Compliance verification | Medium |

### End Users

**User Group 1: Portfolio Directors / Investment Managers (Primary Users)**
- **Size:** 25 users
- **Frequency of Use:** Daily, 3-4 hours per day
- **Technical Proficiency:** Medium
- **Key Needs:** Quick access to client mandates, KPIs, and performance data

**User Group 2: Compliance / Risk Officers**
- **Size:** 8 users
- **Frequency of Use:** Daily, 2-3 hours per day
- **Technical Proficiency:** Medium
- **Key Needs:** Audit trails, document version control, compliance reporting

**User Group 3: Client Servicing / Relationship Managers**
- **Size:** 15 users
- **Frequency of Use:** Daily, 4-5 hours per day
- **Technical Proficiency:** Medium
- **Key Needs:** Client information access, document sharing, status updates

**User Group 4: Operations Managers**
- **Size:** 10 users
- **Frequency of Use:** Daily, 2-3 hours per day
- **Technical Proficiency:** Medium-High
- **Key Needs:** Workflow management, data accuracy, system administration

---

## User Personas

### Persona 1: Sarah Chen - Senior Portfolio Director

**Background:**
- **Demographics:** 42 years old, 15 years with HSBC, MBA from INSEAD
- **Experience:** 20 years in asset management, manages $2B in client mandates
- **Goals:** Maximize portfolio performance, provide excellent client service, minimize administrative overhead

**Needs:**
- Quickly access client mandate details and investment guidelines
- View real-time portfolio performance and attribution
- Access historical reports and client communications
- Generate ad-hoc reports for client meetings

**Pain Points:**
- Wastes 2-3 hours daily switching between systems
- Cannot access critical information on mobile when traveling
- Struggles to find specific documents quickly
- Manually compiles data from multiple sources for client reports

**Quote:** "I spend more time looking for information than analyzing it. If I could have everything in one place, I could focus on what really matters - managing my clients' portfolios."

### Persona 2: James Liu - Compliance Officer

**Background:**
- **Demographics:** 38 years old, 8 years with HSBC, CFA charterholder
- **Experience:** 12 years in compliance and risk management
- **Goals:** Ensure regulatory compliance, pass audits, mitigate operational risks

**Needs:**
- Complete audit trail of all document access and modifications
- Ability to quickly generate compliance reports
- Visibility into who accessed what information and when
- Evidence of proper access controls and data governance

**Pain Points:**
- Cannot easily track document access across fragmented systems
- Audit preparation takes 2 weeks of manual data gathering
- Limited visibility into system access patterns
- Difficult to demonstrate compliance to regulators

**Quote:** "When auditors ask for documentation, I shouldn't have to spend days tracking it down across five different systems. We need one place with complete audit trails."

### Persona 3: Emily Wong - Client Relationship Manager

**Background:**
- **Demographics:** 31 years old, 5 years with HSBC, finance degree
- **Experience:** 7 years in client servicing for institutional clients
- **Goals:** Build strong client relationships, respond quickly to inquiries, provide excellent service

**Needs:**
- Instant access to client information during calls
- Ability to quickly share documents with clients
- Visibility into mandate onboarding status
- Mobile access when visiting clients

**Pain Points:**
- Cannot answer client questions immediately, must call back
- Must log into multiple systems to find information
- No mobile access means cannot work effectively on-site
- Difficult to track status of client requests

**Quote:** "Clients expect immediate answers. When I have to say 'let me check three systems and call you back,' it doesn't inspire confidence."

---

## Use Cases

### Use Case 1: Access Client Portfolio Performance Report

**Actor:** Portfolio Director (Sarah Chen)
**Goal:** View and download the latest performance report for a specific client mandate
**Frequency:** 5-10 times per day

**Preconditions:**
- User is authenticated via HSBC SSO
- User has permission to access the client mandate
- Performance data is available from Clearwater

**Main Flow:**
1. User logs into portal with SSO credentials
2. User navigates to KPI Dashboard
3. User selects client from dropdown or search
4. System displays latest performance metrics and charts
5. User clicks "View Full Report"
6. System retrieves report from Clearwater integration
7. Report displayed in embedded viewer
8. User downloads report as PDF
9. System logs access in audit trail

**Alternative Flows:**
- **Alt 1 (Historical Report):** User selects different time period from date picker, system retrieves historical report
- **Alt 2 (Multiple Clients):** User selects multiple clients for comparison view
- **Alt 3 (Mobile Access):** User accesses from tablet, system provides optimized mobile view

**Exception Flows:**
- **Error 1 (Data Unavailable):** Clearwater system down - system displays cached data with timestamp and warning
- **Error 2 (No Permission):** User lacks access - system displays error message and logs attempted access
- **Error 3 (Report Not Found):** Report generation failed - system displays error and offers to notify operations

**Postconditions:**
- User has downloaded or viewed the report
- Access logged in audit system with user ID, timestamp, client ID
- Recent access added to user's dashboard for quick re-access

### Use Case 2: Upload Mandate Document with Workflow Integration

**Actor:** Operations Manager
**Goal:** Upload signed investment mandate document and trigger approval workflow
**Frequency:** 3-5 times per week

**Preconditions:**
- User is authenticated and has upload permissions
- Signed document received from client
- Client and mandate records exist in system

**Main Flow:**
1. User navigates to Client Document Inventory
2. User clicks "Upload Document"
3. System displays upload modal with metadata form
4. User selects document file (drag-and-drop or file picker)
5. User fills in metadata (client, mandate, document type, description)
6. User adds tags (e.g., "contract", "signed", "2025")
7. System validates file (type, size, virus scan)
8. User clicks "Upload"
9. System uploads file to Cloud Storage
10. System creates document record in database
11. System triggers IBM BPM workflow for approval
12. System sends notification to approvers
13. System displays success message with document ID
14. Modal closes, document appears in inventory list

**Alternative Flows:**
- **Alt 1 (Bulk Upload):** User selects multiple files, system processes each with same metadata template
- **Alt 2 (Version Upload):** Existing document selected, system creates new version and links to original

**Exception Flows:**
- **Error 1 (Invalid File Type):** System rejects file, displays allowed types
- **Error 2 (File Too Large):** System rejects file > 50MB, suggests compression
- **Error 3 (Virus Detected):** System quarantines file, notifies security team
- **Error 4 (Upload Failure):** Network interruption - system allows retry with resume capability

**Postconditions:**
- Document uploaded and stored securely
- Metadata indexed for search
- Workflow triggered in IBM BPM
- Upload logged in audit trail
- Notifications sent to relevant stakeholders

---

## Functional Requirements

### Core Functionality

**REQ-F-001: Single Sign-On Authentication**
- **Priority:** Must Have
- **Rationale:** Security requirement, user convenience
- **Acceptance Criteria:**
  - [ ] Users authenticate using HSBC SSO (OpenAM)
  - [ ] Session timeout after 30 minutes of inactivity
  - [ ] Seamless token refresh without user interaction
  - [ ] Logout clears all session data

**REQ-F-002: Role-Based Access Control**
- **Priority:** Must Have
- **Rationale:** Security and compliance requirement
- **Acceptance Criteria:**
  - [ ] Four roles supported: Viewer, Approver, Operations, Admin
  - [ ] Access controls enforced at API and UI layers
  - [ ] Users only see clients/mandates they're assigned to
  - [ ] Admin can manage user roles and permissions

**REQ-F-003: Document Upload and Management**
- **Priority:** Must Have
- **Rationale:** Core functionality for document centralization
- **Acceptance Criteria:**
  - [ ] Support file types: PDF, DOCX, XLSX, PNG, JPG
  - [ ] Maximum file size: 50MB per file
  - [ ] Automatic virus scanning on upload
  - [ ] Metadata capture: client, mandate, type, tags, description
  - [ ] Bulk upload support (up to 10 files)
  - [ ] Version control with change history

**REQ-F-004: Full-Text Document Search**
- **Priority:** Must Have
- **Rationale:** Enable quick information retrieval
- **Acceptance Criteria:**
  - [ ] Search across document titles, descriptions, and tags
  - [ ] Filter by client, mandate, document type, date range
  - [ ] Results returned in < 2 seconds
  - [ ] Sort by relevance, date, or title
  - [ ] Pagination support (20 results per page)

**REQ-F-005: Mandate Onboarding Dashboard**
- **Priority:** Must Have
- **Rationale:** Visibility into onboarding status
- **Acceptance Criteria:**
  - [ ] Display all active onboarding workflows
  - [ ] Show workflow stage and completion percentage
  - [ ] Integration with Appian for real-time status
  - [ ] Alert for overdue tasks
  - [ ] Drill-down to task details

**REQ-F-006: KPI Performance Dashboard**
- **Priority:** Must Have
- **Rationale:** Real-time visibility into portfolio performance
- **Acceptance Criteria:**
  - [ ] Display key performance metrics (returns, risk, benchmarks)
  - [ ] Integration with Clearwater for data
  - [ ] Visualization: charts, tables, graphs
  - [ ] Time period selection (MTD, QTD, YTD, custom)
  - [ ] Export to PDF and Excel

**REQ-F-007: Audit Logging**
- **Priority:** Must Have
- **Rationale:** Compliance and security requirement
- **Acceptance Criteria:**
  - [ ] Log all document access (view, download, upload, delete)
  - [ ] Log all authentication events
  - [ ] Log all permission changes
  - [ ] Capture user ID, IP address, timestamp, action
  - [ ] Logs immutable and stored for 7 years
  - [ ] Logs integrated with HSBC SIEM

### Data Requirements

**REQ-D-001: Client Data**
- **Description:** Master client information for all mandates
- **Source:** HSBC CRM (MS Dynamics), manual entry
- **Format:** JSON via REST API
- **Quality:** 100% accuracy required, weekly validation

**REQ-D-002: Mandate Data**
- **Description:** Investment mandate details and guidelines
- **Source:** Appian workflows, manual entry
- **Format:** JSON via REST API
- **Quality:** Real-time synchronization required

**REQ-D-003: Performance Data**
- **Description:** Portfolio performance metrics and attribution
- **Source:** Clearwater analytics platform
- **Format:** JSON via REST API, daily batch files
- **Quality:** T+1 data freshness (next business day)

**REQ-D-004: Document Metadata**
- **Description:** Searchable metadata for all documents
- **Source:** User-provided during upload, system-generated
- **Format:** Structured data in PostgreSQL
- **Quality:** Mandatory fields enforced, validation on input

### Integration Requirements

**REQ-I-001: Appian Workflow Integration**
- **System:** AMG Appian workflows
- **Purpose:** Mandate onboarding status and workflow management
- **Method:** REST API
- **Frequency:** Real-time webhook + 15-minute polling fallback

**REQ-I-002: Clearwater Integration**
- **System:** Clearwater analytics and reporting
- **Purpose:** Performance data and client reports
- **Method:** REST API + SSO embed
- **Frequency:** Daily batch load + on-demand API calls

**REQ-I-003: IBM BPM Integration**
- **System:** IBM BPM document workflows
- **Purpose:** Document approval workflows
- **Method:** REST API webhooks
- **Frequency:** Real-time on document upload

**REQ-I-004: Qlik Sense Integration**
- **System:** Qlik Sense BI dashboards
- **Purpose:** KPI visualization and analysis
- **Method:** Embedded iframe with SSO
- **Frequency:** Real-time user access

---

## Non-Functional Requirements

### Performance

**REQ-P-001: API Response Time**
- Maximum response time: 300ms for 95% of requests
- Rationale: User experience and productivity

**REQ-P-002: UI Load Time**
- Initial page load: < 2 seconds on broadband connection
- Rationale: User experience and adoption

**REQ-P-003: Search Performance**
- Search results: < 2 seconds for 95% of queries
- Rationale: Core functionality must be fast

**REQ-P-004: Concurrent Users**
- Support 500 simultaneous users without degradation
- Rationale: Peak usage during month-end reporting

### Usability

**REQ-U-001: Mobile Responsiveness**
- Full functionality on tablets (iPad, Android)
- View-only functionality on smartphones
- Rationale: Users need access while traveling

**REQ-U-002: Accessibility**
- WCAG 2.1 Level AA compliance
- Screen reader support
- Rationale: Inclusive design and regulatory compliance

**REQ-U-003: Intuitive Navigation**
- Maximum 3 clicks to reach any major function
- Consistent navigation across all modules
- Rationale: Minimize training requirements

### Security

**REQ-S-001: Authentication**
- SSO via HSBC OpenAM (mandatory)
- JWT token with 30-minute expiration
- Rationale: Enterprise security standard

**REQ-S-002: Authorization**
- Role-based access control (4 roles minimum)
- Document-level permissions
- Rationale: Data security and compliance

**REQ-S-003: Encryption**
- TLS 1.2+ for all data in transit
- GCP-managed encryption at rest
- Rationale: Protect sensitive financial data

**REQ-S-004: Audit Logging**
- 100% of data access logged
- Logs retained for 7 years
- Rationale: Regulatory compliance (HKMA)

### Compliance

**REQ-C-001: Data Residency**
- All data stored in Hong Kong (GCP asia-east2)
- No data transfer outside approved jurisdictions
- Rationale: HKMA requirements

**REQ-C-002: Regulatory Compliance**
- Compliant with HKMA regulations
- GDPR-compliant for EU clients
- SOC 2 Type II certified
- Rationale: Financial services regulatory requirements

**REQ-C-003: Data Retention**
- Client documents: 7 years minimum
- Audit logs: 7 years minimum
- User data: As per privacy policy
- Rationale: HKMA and tax regulations

### Reliability

**REQ-R-001: Availability**
- 99.9% uptime SLA (8.76 hours downtime per year)
- Planned maintenance windows: Saturday 2-6 AM HKT
- Rationale: Business-critical application

**REQ-R-002: Disaster Recovery**
- RPO (Recovery Point Objective): 1 hour
- RTO (Recovery Time Objective): 4 hours
- Rationale: Business continuity requirements

**REQ-R-003: Backup Strategy**
- Daily automated backups
- 30-day retention for databases
- 90-day soft delete for documents
- Rationale: Data protection and recovery

---

## Success Metrics

### Key Performance Indicators (KPIs)

**KPI 1: User Adoption Rate**
- **Current:** 0% (new system)
- **Target:** 80% of target users (100 of 125) within 3 months
- **Timeline:** Q1 2026
- **Measurement Method:** Active user count from authentication logs

**KPI 2: Document Retrieval Time**
- **Current:** 5 minutes average
- **Target:** < 30 seconds for 90% of searches
- **Timeline:** From go-live
- **Measurement Method:** Application performance monitoring

**KPI 3: User Productivity Gain**
- **Current:** 0 hours saved (baseline)
- **Target:** 10 hours saved per user per week (1,250 hours total weekly)
- **Timeline:** 6 months post-launch
- **Measurement Method:** User survey and time-tracking study

**KPI 4: System Availability**
- **Current:** N/A (new system)
- **Target:** 99.9% uptime
- **Timeline:** Ongoing from go-live
- **Measurement Method:** Uptime monitoring and incident logs

**KPI 5: Client Inquiry Response Time**
- **Current:** 2-4 hours average
- **Target:** < 30 minutes for 80% of inquiries
- **Timeline:** 6 months post-launch
- **Measurement Method:** CRM ticketing system

**KPI 6: Compliance Audit Preparation Time**
- **Current:** 2 weeks
- **Target:** 2 days
- **Timeline:** First audit post-launch
- **Measurement Method:** Audit team time tracking

### Success Criteria

- [ ] 80% user adoption within 3 months of launch
- [ ] All "Must Have" functional requirements implemented
- [ ] All acceptance criteria met
- [ ] User acceptance testing passed with >85% satisfaction
- [ ] Performance targets achieved
- [ ] Security requirements satisfied
- [ ] KPI targets on track at 6-month review

---

## Constraints and Assumptions

### Constraints

**Technical Constraints:**
- Must integrate with existing HSBC SSO (OpenAM) - no alternative authentication methods allowed
- Must use GCP as cloud provider (per ADR-001)
- Must comply with HSBC cybersecurity standards v2.1
- Cannot modify existing Appian, Clearwater, or IBM BPM systems - integration only

**Business Constraints:**
- Maximum budget: $500K for 3-year TCO
- Must launch MVP by Q4 2025 (4-month development timeline)
- Cannot disrupt existing operations during migration
- Must support 125 users minimum

**Budget Constraints:**
- Development: $200K
- Cloud infrastructure (3 years): $420K (within $500K total)
- Training and change management: $50K
- Contingency: $30K

**Regulatory Constraints:**
- HKMA compliance mandatory
- Data must remain in Hong Kong jurisdiction
- 7-year audit trail required
- SOC 2 Type II certification required within 1 year

### Assumptions

1. **Assumption:** HSBC will provide API access to all required systems (Appian, Clearwater, IBM BPM, Qlik, CRM)
   - **Impact if incorrect:** Major delays or inability to integrate
   - **Validation method:** Confirm API availability and documentation with HSBC IT

2. **Assumption:** Current user base of 125 will not grow significantly (>20%) in first year
   - **Impact if incorrect:** May exceed performance and cost projections
   - **Validation method:** Business growth projections from finance team

3. **Assumption:** Users have access to modern web browsers (Chrome, Edge, Safari latest 2 versions)
   - **Impact if incorrect:** May need to support legacy browsers, increasing development cost
   - **Validation method:** IT survey of user workstations

4. **Assumption:** Existing document formats are compatible with standard viewers
   - **Impact if incorrect:** May need custom viewers or conversion tools
   - **Validation method:** Sample document analysis

5. **Assumption:** Network connectivity to GCP is reliable (>99% uptime)
   - **Impact if incorrect:** User experience degraded, may need offline capabilities
   - **Validation method:** Network assessment by HSBC IT

### Dependencies

- **Dependency 1:** HSBC SSO (OpenAM) availability and API access
  - Status: In Progress (API documentation received)
  - Owner: HSBC IT Infrastructure Team

- **Dependency 2:** GCP project provisioning and network setup
  - Status: Complete
  - Owner: Prive Infrastructure Team

- **Dependency 3:** Appian API access and webhook configuration
  - Status: Pending (waiting on Appian team)
  - Owner: HSBC Appian Administrator

- **Dependency 4:** Clearwater API credentials and documentation
  - Status: Complete
  - Owner: HSBC Data Team

- **Dependency 5:** IBM BPM integration specification
  - Status: In Progress
  - Owner: HSBC BPM Team

---

## Risks and Mitigation

| Risk | Probability | Impact | Mitigation Strategy | Owner |
|------|------------|--------|---------------------|-------|
| Integration delays with external systems | High | High | Early engagement with system owners, parallel development with mocked APIs, contingency time in schedule | Technical Lead |
| User adoption resistance | Medium | High | Comprehensive training program, phased rollout, executive sponsorship, early user involvement | Product Manager |
| Performance issues at scale | Medium | Medium | Load testing early and often, performance monitoring, auto-scaling infrastructure | Technical Lead |
| Security vulnerabilities discovered | Low | High | Regular security scans, penetration testing, security review before launch | Security Officer |
| Budget overrun | Medium | Medium | Monthly cost tracking, committed use discounts, contingency budget, scope management | Project Manager |
| Data migration complexity | High | Medium | Thorough migration plan, test migrations, rollback procedures, phased approach | Data Team Lead |
| Regulatory compliance gaps | Low | High | Early compliance review, regular audits, legal consultation, HKMA pre-approval | Compliance Officer |
| Key personnel turnover | Medium | Medium | Documentation, knowledge transfer, cross-training, contractor support | Project Manager |

---

## Out of Scope

- **Mobile native apps** - Mobile-responsive web app only (may be added in Phase 2)
- **Offline functionality** - Online connectivity required
- **Document editing** - Upload/download only, no in-app editing
- **Client-facing portal** - Internal users only in MVP
- **Advanced analytics and AI** - Standard reporting only in MVP
- **Integration with non-HSBC systems** - HSBC internal systems only
- **Custom workflow engine** - Use existing IBM BPM and Appian
- **Video conferencing** - External tools to be used
- **Chat/messaging** - Use existing HSBC Teams/Slack

---

## Open Questions

1. **Question:** Should we support document co-authoring or collaborative editing?
   - **Decision Needed By:** 2025-10-15
   - **Owner:** Product Manager
   - **Status:** Under evaluation with users

2. **Question:** What level of customization should admins have over dashboards?
   - **Decision Needed By:** 2025-10-20
   - **Owner:** UX Designer
   - **Status:** Awaiting user research feedback

3. **Question:** Should we implement notification preferences (email, SMS, in-app)?
   - **Decision Needed By:** 2025-10-25
   - **Owner:** Product Manager
   - **Status:** Open

---

## Approval and Sign-off

| Role | Name | Status | Date | Comments |
|------|------|--------|------|----------|
| Business Owner | Michael Wong | Approved | 2025-09-20 | Approved with budget confirmed |
| Product Manager | Lisa Chen | Approved | 2025-09-18 | Requirements validated with users |
| Technical Lead | David Kim | Approved | 2025-09-19 | Technical feasibility confirmed |
| Compliance Officer | James Liu | Approved | 2025-09-17 | Compliance requirements met |
| Finance Director | Linda Tan | Approved | 2025-09-20 | Budget approved |

---

## References

- [HSBC Client Portal Technical Requirements Document](../hsbc-tech-doc.md)
- [Market Research: Client Portal Trends 2025](internal-link)
- [User Research Findings Report](internal-link)
- [Competitive Analysis: Asset Management Portals](internal-link)
- [HKMA Regulatory Guidelines](external-link)

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-08-15 | Product Team | Initial draft |
| 1.5 | 2025-09-10 | Product Team | Added detailed use cases, updated after user research |
| 2.0 | 2025-09-20 | Product Team | Final version with all stakeholder approvals |

---

## Appendix

### User Research Data

**User Interviews (August 2025):**
- 15 users interviewed across all roles
- 80% expressed frustration with current system fragmentation
- Top requested features: unified search, mobile access, SSO
- Average time spent switching systems: 2.5 hours per day

**Survey Results (N=50):**
- 92% want consolidated view of client information
- 88% want mobile access for on-the-go work
- 76% want automated compliance reporting
- 68% want integration with existing tools rather than replacements

### Competitive Analysis

**Competitor A (BlackRock Aladdin):**
- Comprehensive platform but very expensive ($M+ implementation)
- Strong analytics but steep learning curve
- Not cost-effective for our scale

**Competitor B (SS&C Geneva):**
- Good portfolio management features
- Limited document management
- Legacy technology stack

**Competitor C (Custom Portal - JP Morgan):**
- Internal development similar to our approach
- Reported 40% productivity improvement
- 18-month development timeline (longer than our target)

### Cost-Benefit Analysis

**Investment:**
- Development: $200K
- Infrastructure (3 years): $420K (GCP)
- Training: $50K
- Total: $670K

**Benefits (Annual):**
- Productivity gains: $400K (10 hours/week * 125 users * $32/hour)
- Error reduction: $50K (fewer manual reconciliations)
- Compliance efficiency: $30K (faster audits)
- Client retention: $20K (improved satisfaction)
- Total Annual: $500K

**ROI:**
- Break-even: 16 months
- 3-year ROI: 124%
- NPV (3 years, 10% discount): $325K
