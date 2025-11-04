---
# Document Metadata
title: "Functional Requirement: Appian BPM Integration"
status: draft
version: 1.0
author: Project Team
created: 2025-10-23
last_updated: 2025-10-23
reviewers:
  - Wilson C W TAI (Lead Solution Architect)
  - Jason Morrissey (Initiative Lead)
  - HSBC Appian Team
  - HSBC Operations Team
related_docs:
  - requirements/business-requirements/client-portal-mvp.md
  - requirements/business-requirements/user-personas-am.md
  - requirements/business-requirements/GAP-ANALYSIS.md
  - requirements/functional-requirements/integration-clearwater.md

# Integration Metadata
integration:
  system_name: "Appian BPM"
  vendor: "Appian Corporation"
  purpose: "Mandate onboarding workflow automation"
  criticality: "High - MVP Critical"
  integration_type: "Webhook + API (Hybrid)"
  data_flow: "Bidirectional"
  mvp_priority: "Critical"
---

# Functional Requirement: Appian BPM Integration

## Executive Summary

### Purpose
This document defines the functional requirements for integrating Appian BPM (Business Process Management) platform with the HSBC Asset Management Client Portal. Appian manages mandate onboarding workflows, tracking the multi-step process from initial client request through legal documentation, compliance approval, custody setup, and final mandate activation.

### Integration Overview

**System:** Appian BPM (Business Process Management Platform)
**Primary Function:** Mandate onboarding workflow automation and tracking
**Integration Type:** Webhook + API (Bidirectional)
**MVP Criticality:** High - Required for mandate onboarding transparency
**Expected MVP Delivery:** Q4 2025

**Key Capabilities Exposed:**
- Mandate onboarding workflow status tracking
- Real-time workflow event notifications (webhooks)
- Workflow initiation from portal
- SLA monitoring and bottleneck identification
- Document checklist tracking
- Approval workflow visibility

### Integration Architecture Decision

After evaluating three integration approaches, this document recommends a **Hybrid Webhook + API** approach for MVP, with option to enhance post-MVP.

---

## Business Context

### Current State (Pre-Portal)

**How mandate onboarding works today:**

1. **Fragmented Visibility**
   - Appian workflows exist but are only visible to operations staff
   - Client Relations teams have limited visibility into onboarding progress
   - Clients must email/call for status updates
   - No self-service portal for tracking

2. **Manual Status Updates**
   - Client Relations Manager manually checks Appian
   - Operations team sends email updates at milestones
   - No proactive alerts for delays or blockers
   - Status reporting requires manual effort

3. **Limited Analytics**
   - No aggregated view of onboarding pipeline
   - SLA breaches identified reactively
   - Bottleneck analysis requires manual data extraction
   - No trend visibility across multiple mandates

4. **System Access Challenges**
   - Not all staff have Appian licenses
   - Appian UI requires training
   - Mobile access to Appian limited
   - Client-facing teams need simplified view

### Pain Points

**For Client Relations Managers:**
- Cannot quickly answer client questions about onboarding status
- Must log into separate Appian system to check progress
- No proactive alerts when workflows stall
- Difficult to explain complex workflow steps to clients

**For Operations Managers:**
- No dashboard view of all active onboarding workflows
- SLA breaches discovered too late to intervene
- Cannot easily identify systemic bottlenecks
- Reporting requires manual Appian data extraction

**For Portfolio Directors:**
- Limited visibility into when new mandates will be ready for trading
- Cannot plan investment strategy deployment timing
- No early warning of onboarding delays that might impact commitments

**For Clients (Institutional):**
- No transparency into onboarding progress
- Frequent "where are we?" status inquiry calls
- Cannot track document submission requirements
- Uncertain about go-live timing

### Desired Future State (With Portal Integration)

**Unified Onboarding Visibility:**
- Portal displays real-time status of all onboarding workflows
- Visual workflow progress tracker (e.g., 5-step progress bar)
- Document checklist with submission status
- SLA countdown timers with red/amber/green indicators

**Proactive Notifications:**
- Webhook-driven real-time alerts when workflow advances or stalls
- In-portal notifications for document requests
- Email/SMS alerts for critical milestones
- Escalation alerts for SLA breaches

**Self-Service Workflow Management:**
- Trigger new mandate onboarding from portal (Client Relations)
- Submit documents directly through portal
- Respond to approval requests in portal
- Track historical onboarding timelines

**Analytics & Reporting:**
- Pipeline dashboard showing all active onboardings
- Average onboarding time by mandate type
- Bottleneck identification (which steps take longest)
- SLA compliance rates and trends

---

## Integration Architecture Decision

### Options Evaluated

#### Option 1: Embed Appian Native UI (Iframe)

**Approach:**
- Embed Appian workflow UI directly in portal via iframe
- SSO integration for seamless authentication
- Native Appian interface with minimal customization

**Pros:**
- ✅ Fast implementation (2-3 weeks)
- ✅ Zero custom UI development required
- ✅ Full Appian feature set available
- ✅ Appian maintains and updates UI
- ✅ No data synchronization challenges

**Cons:**
- ❌ Inconsistent user experience (Appian UI != Portal UI)
- ❌ Limited customization for AM-specific branding
- ❌ Requires Appian licenses for all portal users
- ❌ Mobile responsiveness depends on Appian
- ❌ Cannot selectively show/hide features
- ❌ Difficult to integrate with other portal features (e.g., client context)
- ❌ No control over page layout and navigation

**Technical Feasibility:** High
**Implementation Effort:** Low (2-3 weeks)
**Licensing Cost:** High (per-user Appian licenses)

---

#### Option 2: Custom UI with Appian API (Full Custom)

**Approach:**
- Build custom onboarding tracker UI in portal
- Use Appian REST APIs to retrieve workflow status
- Use Appian webhooks for real-time event notifications
- Complete custom UX aligned with portal design

**Pros:**
- ✅ Fully customized UX matching portal design
- ✅ Selective feature exposure (show only relevant data)
- ✅ Integrated with portal context (client data, permissions)
- ✅ Mobile-optimized custom responsive design
- ✅ Lower ongoing licensing costs (fewer Appian licenses)
- ✅ Can combine Appian data with other systems

**Cons:**
- ❌ Higher initial development effort (2-3 months)
- ❌ Requires Appian API access and documentation
- ❌ Must maintain custom code for UI changes
- ❌ Need to handle API rate limits and errors
- ❌ Complex webhook infrastructure required
- ❌ Data synchronization and caching challenges

**Technical Feasibility:** Medium (depends on Appian API availability)
**Implementation Effort:** High (2-3 months)
**Licensing Cost:** Lower (API access + limited user licenses)

---

#### Option 3: Hybrid Webhook + API (Recommended for MVP)

**Approach:**
- **Primary:** Use Appian webhooks for real-time event notifications
- **Secondary:** Use Appian REST APIs for on-demand status queries
- **MVP UI:** Simplified custom workflow tracker in portal
- **Power User Access:** Link to native Appian for advanced features

**Implementation Details:**

**Phase 1 - MVP (Q4 2025):**
1. **Webhook Integration**
   - Appian sends webhook on workflow milestones (started, advanced, completed, stalled)
   - Portal receives webhook, updates cached workflow status
   - Triggers in-portal notifications to relevant users

2. **Custom Dashboard UI**
   - Simple workflow status dashboard (table or card view)
   - 5-step progress indicator (Request → Documents → Approval → Setup → Active)
   - Document checklist with upload status
   - SLA timer with visual indicators
   - "View in Appian" deep link for power users

3. **API Query on Demand**
   - Fetch full workflow details when user clicks into specific mandate
   - Retrieve workflow history and audit trail
   - Get document submission status
   - Check approval queue status

4. **Minimal Write Operations**
   - "Initiate Onboarding" button (Client Relations only) triggers Appian API
   - Document upload through portal, pushed to Appian via API
   - Comment submission capability

**Phase 2 - Post-MVP (H1 2026):**
5. **Enhanced Custom UI**
   - Interactive workflow diagram
   - Drag-and-drop document uploads
   - Approval workflow embedded in portal
   - Historical analytics and trends

6. **Advanced Integrations**
   - Appian workflow data combined with Clearwater AUM data
   - Auto-population of workflow fields from MS Dynamics (client data)
   - Integration with document signing (DocuSign/Adobe Sign)

**Pros:**
- ✅ Balanced approach - fast MVP, enhanced later
- ✅ Custom UX for most common workflows
- ✅ Real-time updates via webhooks
- ✅ Lower licensing costs than full iframe
- ✅ Graceful degradation (API down → show cached data)
- ✅ Can selectively enhance features over time
- ✅ Power users can still access full Appian for complex cases

**Cons:**
- ⚠️ Moderate development effort for MVP (1-2 months)
- ⚠️ Requires webhook infrastructure setup
- ⚠️ Need to handle webhook authentication and security
- ⚠️ Data caching and synchronization logic required

**Technical Feasibility:** Medium-High (depends on Appian API/webhook support)
**Implementation Effort:** Medium (1-2 months for MVP)
**Licensing Cost:** Medium (API access + limited licenses for power users)

---

### Selected Approach: Hybrid Webhook + API

**Recommendation:** Implement Option 3 (Hybrid Webhook + API) for MVP

**Rationale:**

1. **User Experience Priority**
   - Client Relations and Operations need simplified, mobile-friendly workflow tracking
   - Embedding native Appian UI creates inconsistent experience
   - Custom dashboard aligns with portal design language

2. **Real-Time Requirements**
   - Mandate onboarding involves time-sensitive milestones
   - Webhooks provide instant notifications without polling
   - Proactive alerts critical for SLA management

3. **Licensing Economics**
   - Not all portal users need full Appian access
   - API + webhook reduces per-user license costs
   - Power users (Operations) retain direct Appian access

4. **Phased Delivery**
   - MVP delivers core visibility quickly (1-2 months)
   - Can enhance with richer features post-MVP
   - Avoids big-bang integration risk

5. **Integration Flexibility**
   - Webhook + API architecture allows combining Appian data with other systems
   - Can correlate onboarding status with Clearwater AUM data
   - Easier to build cross-system dashboards

**MVP Scope (Q4 2025):**
- Webhook receiver for workflow events
- Simple workflow status dashboard (read-only)
- Document checklist tracker
- SLA monitoring with visual indicators
- "Initiate Onboarding" workflow trigger (write)
- Deep link to Appian for power users

**Post-MVP Enhancements (H1 2026):**
- Interactive workflow diagram
- In-portal approval workflows
- Advanced analytics and trends
- Document signing integration

---

## Use Cases

### Use Case 1: Track Mandate Onboarding Progress

**Actor:** Michelle Lee (Client Relations Manager)
**Goal:** Check the status of a client's mandate onboarding workflow to answer client inquiry
**Frequency:** Multiple times daily (as needed)
**Priority:** High

**Preconditions:**
- Michelle is authenticated in portal
- Michelle has permission to view client's onboarding workflows
- Mandate onboarding was previously initiated in Appian
- Webhook integration is operational

**Main Flow:**

1. **Client Inquiry Trigger**
   - Client emails Michelle: "When will our new equity mandate be ready to start trading?"
   - Michelle navigates to Client Portal → Client Profile → "Mandates" tab

2. **View Onboarding Pipeline**
   - Portal displays table of all mandates for this client
   - Columns: Mandate Name, Asset Class, Status, Progress, SLA Status, Next Step, Initiated Date
   - Michelle sees "APAC Equities Mandate - Class A" with status "In Progress - 60% Complete"

3. **View Detailed Progress**
   - Michelle clicks on mandate name to view details
   - Portal displays 5-step progress tracker:
     - ✅ **Request Received** (Completed 2025-10-01)
     - ✅ **Documents Submitted** (Completed 2025-10-08)
     - ⏳ **Compliance Approval** (In Progress - 3 days remaining)
     - ⬜ **Custody Setup** (Pending)
     - ⬜ **Mandate Active** (Pending)

4. **Check Document Status**
   - Portal shows document checklist:
     - ✅ Investment Management Agreement (IMA) - Signed
     - ✅ KYC Documentation - Submitted
     - ✅ Risk Profile Questionnaire - Completed
     - ⏳ Compliance Approval Form - Pending (awaiting David Wong signature)
     - ⬜ Custody Account Opening - Not Started

5. **Review SLA Timer**
   - Portal shows SLA countdown: "🟡 7 days remaining (Target: 2025-10-30)"
   - SLA status: Amber (on track but approaching deadline)

6. **View Recent Activity**
   - Portal displays workflow history:
     - 2025-10-22 14:30 - Documents forwarded to Compliance
     - 2025-10-21 16:00 - KYC verification completed
     - 2025-10-20 11:00 - IMA signed by client
     - 2025-10-15 09:00 - Documents uploaded by Michelle

7. **Identify Next Step**
   - Portal highlights: "⏳ Waiting for: Compliance approval from David Wong (Operations)"
   - Portal provides contact link: "Email David" button

8. **Communicate to Client**
   - Michelle composes email to client:
     - "Your mandate is 60% complete and on track."
     - "Documents are currently with our Compliance team for approval."
     - "Expected completion: October 30th."
     - "I'll notify you immediately once approved."

9. **Set Follow-Up Reminder**
   - Michelle clicks "Set Reminder" button
   - Selects reminder date: October 25th (5 days before SLA)
   - Portal will send Michelle notification if workflow hasn't advanced

10. **Receive Real-Time Update (Later)**
    - David Wong approves compliance form in Appian
    - Appian sends webhook to portal: "Workflow Advanced - Compliance Approved"
    - Portal updates cached status
    - Michelle receives in-portal notification: "APAC Equities Mandate advanced to Custody Setup"
    - Michelle can proactively notify client of progress

**Alternative Flows:**

**Alt 1: Multiple Mandates in Progress**
- If client has 3+ mandates in onboarding, portal shows summary table
- Michelle can filter by status (All / In Progress / Completed / Stalled)
- Michelle can sort by SLA urgency (ascending time remaining)

**Alt 2: Historical Completed Mandate**
- Michelle needs to reference timeline of previously completed mandate
- Michelle clicks "Show Completed" filter
- Portal displays completed mandates with final completion date
- Michelle can view full workflow history for reference

**Alt 3: Mobile Access**
- Michelle is offsite and checks status on mobile phone
- Portal responsive design adapts workflow tracker to mobile screen
- Simplified card view shows key info: Status, Progress %, SLA
- "View Full Details" expands to show complete workflow

**Exception Flows:**

**Error 1: Appian API Unavailable**
- Portal attempts to fetch latest workflow details via API
- API request times out after 5 seconds
- Portal displays cached workflow status with warning: "⚠️ Data as of 2025-10-22 14:00 - Live status unavailable"
- Portal provides "Retry" button
- Portal shows "View in Appian" link as fallback

**Error 2: Webhook Delayed**
- Appian workflow advances but webhook delivery delayed (network issue)
- Portal shows stale status for up to 15 minutes
- Background job polls Appian API every 15 minutes as backup
- Portal eventually syncs and updates status
- No user action required

**Error 3: Workflow Stalled (SLA Breach Risk)**
- Compliance approval step exceeds 5 days (normal is 2-3 days)
- Portal status changes to: "🔴 SLA Risk - Delayed"
- Michelle receives alert notification: "APAC Equities Mandate delayed at Compliance stage"
- Portal highlights escalation action: "Escalate to Operations Manager"
- Michelle clicks "Escalate" button, portal sends alert to David Wong

**Error 4: Missing Permissions**
- Michelle attempts to view mandate for client outside her assigned portfolio
- Portal displays: "❌ Access Denied - This mandate is managed by Sarah Chen's team"
- Portal suggests: "Contact Sarah Chen for status updates"

**Postconditions:**
- Michelle has current visibility into mandate onboarding status
- Michelle can confidently communicate timeline to client
- Workflow status is cached in portal database (refreshed every 15 min or via webhook)
- Audit log records Michelle's access to workflow details

**Success Criteria:**
- Michelle can answer client status inquiry within 1 minute
- Workflow status is accurate within 15 minutes (webhook) or real-time (ideal)
- SLA countdown timer clearly indicates urgency (red/amber/green)
- Mobile experience allows checking status from anywhere
- 95% of status checks do not require opening Appian directly

**Acceptance Criteria:**
- [ ] Portal displays 5-step progress tracker for all active mandates
- [ ] Document checklist shows submission status for each required document
- [ ] SLA timer displays days remaining with color-coded urgency
- [ ] Workflow history shows last 10 events with timestamps
- [ ] "Next Step" field clearly identifies who needs to act
- [ ] Real-time webhook updates reflect status within 1 minute
- [ ] Fallback API polling updates status within 15 minutes if webhook fails
- [ ] Mobile responsive design adapts workflow view to small screens
- [ ] "View in Appian" deep link opens correct workflow in Appian (SSO)
- [ ] Access controls enforce viewing permissions based on client assignment

---

### Use Case 2: Initiate New Mandate Onboarding Workflow

**Actor:** Michelle Lee (Client Relations Manager)
**Goal:** Start a new mandate onboarding workflow directly from the portal
**Frequency:** Weekly (2-5 new mandates per month)
**Priority:** High

**Preconditions:**
- Michelle is authenticated in portal with "Initiate Onboarding" permission
- Client profile exists in portal (synced from MS Dynamics)
- Michelle has all required information to populate workflow initiation form
- Appian webhook integration is operational

**Main Flow:**

1. **Navigate to Initiation Form**
   - Michelle navigates to Client Profile → Mandates tab
   - Michelle clicks "➕ Initiate New Mandate Onboarding" button
   - Portal displays mandate onboarding form

2. **Populate Mandate Details**
   - Michelle fills required fields:
     - **Client Name:** [Auto-populated from context]
     - **Mandate Name:** "APAC Equities Mandate - Class A"
     - **Asset Class:** Equities (dropdown)
     - **Investment Strategy:** APAC Growth (dropdown)
     - **Mandate Type:** Segregated (dropdown: Segregated / Pooled / Commingled)
     - **Target AUM:** HKD 500,000,000
     - **Expected Start Date:** 2025-11-15
     - **Regulatory Jurisdiction:** Hong Kong (dropdown)

3. **Specify Key Contacts**
   - **Portfolio Manager:** Sarah Chen (lookup field)
   - **Operations Manager:** David Wong (lookup field)
   - **Client Contact:** John Smith (auto-populated from MS Dynamics)
   - **Client Email:** john.smith@client.com
   - **Compliance Officer:** [System assigns based on asset class]

4. **Attach Initial Documents**
   - Michelle uploads documents:
     - ✅ Signed Investment Management Agreement (IMA.pdf - 2.4MB)
     - ✅ KYC Documentation (KYC.pdf - 1.8MB)
     - ✅ Risk Profile Questionnaire (RiskProfile.pdf - 0.5MB)
   - Portal validates file types (PDF only) and size (max 10MB per file)
   - Portal displays upload progress bars

5. **Set SLA Expectations**
   - Portal displays default SLA: "30 business days" (based on mandate type)
   - Michelle can override if custom SLA agreed with client
   - Michelle leaves default SLA
   - Portal calculates target completion date: 2025-11-22

6. **Review Summary**
   - Portal displays confirmation summary:
     - Mandate Name: APAC Equities Mandate - Class A
     - Client: ABC Corporation
     - Asset Class: Equities
     - Target AUM: HKD 500M
     - SLA: 30 days (Due: 2025-11-22)
     - Documents: 3 attached
     - Key Contacts: Sarah, David, John
   - Michelle reviews details for accuracy

7. **Submit to Appian**
   - Michelle clicks "Submit Onboarding Request" button
   - Portal displays spinner: "Creating workflow in Appian..."
   - Portal calls Appian API: `POST /workflows/mandate-onboarding`
   - Request payload includes:
     ```json
     {
       "mandateName": "APAC Equities Mandate - Class A",
       "clientId": "CLIENT-12345",
       "assetClass": "Equities",
       "strategy": "APAC Growth",
       "mandateType": "Segregated",
       "targetAUM": 500000000,
       "currency": "HKD",
       "expectedStartDate": "2025-11-15",
       "slaBusinessDays": 30,
       "portfolioManager": "sarah.chen@hsbc.com",
       "operationsManager": "david.wong@hsbc.com",
       "clientContact": "john.smith@client.com",
       "documents": [
         {"name": "IMA.pdf", "type": "IMA", "url": "https://portal.hsbc.com/docs/..."},
         {"name": "KYC.pdf", "type": "KYC", "url": "https://portal.hsbc.com/docs/..."},
         {"name": "RiskProfile.pdf", "type": "Risk", "url": "https://portal.hsbc.com/docs/..."}
       ]
     }
     ```

8. **Receive Workflow ID**
   - Appian API responds with workflow ID: `WF-2025-10-1234`
   - Appian API confirms workflow initiated successfully
   - Portal stores workflow ID in local database linked to mandate record

9. **Display Success Confirmation**
   - Portal displays success message:
     - "✅ Onboarding workflow initiated successfully"
     - "Workflow ID: WF-2025-10-1234"
     - "Target Completion: 2025-11-22"
     - "You will receive notifications as the workflow progresses."
   - Portal navigates to workflow tracking page (Use Case 1)

10. **Receive Initial Webhook Confirmation**
    - Appian sends webhook: "Workflow Started"
    - Portal receives webhook, updates mandate status to "In Progress - 0%"
    - Portal sends email notification to key contacts:
      - **To:** Sarah Chen, David Wong
      - **Subject:** "New Mandate Onboarding Initiated - APAC Equities Mandate - Class A"
      - **Body:** "Michelle Lee has initiated onboarding for ABC Corporation's new equity mandate. Target completion: Nov 22. View details in portal."

11. **Client Notification (Optional)**
    - If "Notify Client" checkbox was selected, portal sends email to client:
      - **To:** john.smith@client.com
      - **Subject:** "Mandate Onboarding Started - APAC Equities Mandate"
      - **Body:** "Thank you for choosing HSBC Asset Management. Your mandate onboarding is underway. Expected completion: November 22. You can track progress in our client portal."

**Alternative Flows:**

**Alt 1: Auto-Population from Proposal**
- If mandate was already defined in MS Dynamics (from sales proposal), Michelle clicks "Import from CRM"
- Portal queries MS Dynamics API for proposal details
- Portal pre-populates form fields from CRM data
- Michelle reviews and confirms details
- Reduces manual data entry

**Alt 2: Draft Save**
- Michelle starts filling form but needs to gather more information
- Michelle clicks "Save Draft" button
- Portal saves partial form data
- Michelle returns later, clicks "Resume Draft"
- Portal loads saved data, Michelle completes and submits

**Alt 3: Bulk Initiation (Future Enhancement)**
- For large clients onboarding multiple mandates simultaneously
- Michelle uploads CSV with mandate details for 5 mandates
- Portal validates CSV format
- Portal creates 5 workflows in Appian via batch API
- Portal displays summary: "5 workflows created successfully"

**Exception Flows:**

**Error 1: Appian API Down**
- Michelle submits form
- Portal attempts to call Appian API
- API request times out after 10 seconds
- Portal displays error: "❌ Unable to initiate workflow - Appian system unavailable"
- Portal saves form data as draft
- Portal suggests: "Your request has been saved. Please try again in a few minutes."
- Portal sends alert to IT support team

**Error 2: Duplicate Workflow Detection**
- Michelle submits form for mandate "APAC Equities Mandate - Class A"
- Appian API responds: "Conflict - Workflow already exists for this mandate"
- Portal displays warning: "⚠️ An onboarding workflow for this mandate already exists (WF-2025-10-1200)"
- Portal offers options:
  - "View Existing Workflow" → Navigate to Use Case 1
  - "Create Anyway (New Version)" → Proceed with new workflow
  - "Cancel" → Return to form

**Error 3: Missing Required Documents**
- Michelle attempts to submit form without uploading IMA document
- Portal validation prevents submission
- Portal highlights missing field: "❌ Investment Management Agreement (IMA) is required"
- Portal suggests: "Please upload signed IMA to proceed"
- Michelle uploads document and resubmits

**Error 4: Invalid File Format**
- Michelle uploads IMA.docx file (Word document)
- Portal validation rejects file: "❌ Only PDF files are accepted for compliance reasons"
- Portal suggests: "Please convert document to PDF and re-upload"

**Error 5: File Size Exceeded**
- Michelle uploads KYC.pdf file (15MB)
- Portal validation rejects: "❌ File size exceeds 10MB limit"
- Portal suggests: "Please compress or split document"

**Error 6: Permission Denied**
- Michelle attempts to assign Sarah Chen as Portfolio Manager
- Michelle doesn't have permission to assign Sarah (different business unit)
- Portal displays error: "❌ You don't have permission to assign Portfolio Managers outside your business unit"
- Portal suggests: "Contact Operations Manager to complete assignment"

**Error 7: Webhook Not Received**
- Workflow successfully created in Appian (API confirms)
- Webhook delivery fails (network issue)
- Portal status remains "Submitting..." for 30 seconds
- Background job polls Appian API to verify workflow existence
- Portal eventually confirms: "✅ Workflow initiated (WF-2025-10-1234)"

**Postconditions:**
- New workflow exists in Appian with status "In Progress"
- Workflow record stored in portal database with Appian workflow ID
- Key contacts notified via email
- Documents uploaded to portal document storage and linked to Appian
- Michelle can track workflow progress via Use Case 1

**Success Criteria:**
- Michelle can initiate workflow from portal without logging into Appian
- Form submission creates workflow in Appian within 5 seconds
- All required data transferred accurately to Appian
- Document uploads attached to Appian workflow
- Key contacts receive email notification within 1 minute
- Workflow tracking page displays correct initial status

**Acceptance Criteria:**
- [ ] Form displays all required fields with appropriate input types (text, dropdown, date, lookup)
- [ ] Client name auto-populates from current client context
- [ ] Document upload supports drag-and-drop and file browser
- [ ] File validation enforces PDF format and 10MB size limit
- [ ] Upload progress bars display for each file
- [ ] Form validation prevents submission with missing required fields
- [ ] API call to Appian completes within 10 seconds
- [ ] Success confirmation displays workflow ID and target completion date
- [ ] Email notifications sent to portfolio manager, operations manager, and client
- [ ] Workflow status updates in real-time when webhook received
- [ ] Error messages are user-friendly and suggest corrective actions
- [ ] "Save Draft" functionality allows resuming incomplete forms
- [ ] "View in Appian" link opens created workflow for verification (SSO)

---

### Use Case 3: Receive Real-Time Workflow Update Notifications

**Actor:** System (Automated) + Michelle Lee (Notification Recipient)
**Goal:** Notify relevant users immediately when mandate onboarding workflows advance or stall
**Frequency:** Continuous (webhook-driven)
**Priority:** Critical

**Preconditions:**
- Appian webhook integration is configured and operational
- Portal webhook receiver endpoint is accessible: `https://portal.hsbc.com/api/webhooks/appian`
- Webhook authentication is configured (HMAC signature or OAuth token)
- Users have notification preferences set in portal

**Main Flow:**

1. **Workflow Event Occurs in Appian**
   - David Wong (Operations Manager) approves compliance documentation in Appian
   - Appian workflow engine advances from "Compliance Approval" to "Custody Setup" stage
   - Appian workflow engine triggers webhook to portal

2. **Appian Sends Webhook**
   - Appian sends POST request to portal webhook endpoint:
     ```http
     POST https://portal.hsbc.com/api/webhooks/appian
     Content-Type: application/json
     X-Appian-Signature: sha256=abc123...
     X-Appian-Event-Type: workflow.advanced

     {
       "eventType": "workflow.advanced",
       "timestamp": "2025-10-22T14:35:27Z",
       "workflowId": "WF-2025-10-1234",
       "workflowName": "Mandate Onboarding: APAC Equities Mandate - Class A",
       "clientId": "CLIENT-12345",
       "clientName": "ABC Corporation",
       "previousStage": "Compliance Approval",
       "currentStage": "Custody Setup",
       "progressPercentage": 75,
       "slaStatus": "on-track",
       "slaRemainingDays": 10,
       "slaTargetDate": "2025-11-01",
       "assignedTo": {
         "name": "David Wong",
         "email": "david.wong@hsbc.com",
         "role": "Operations Manager"
       },
       "completedBy": {
         "name": "David Wong",
         "email": "david.wong@hsbc.com",
         "role": "Operations Manager",
         "timestamp": "2025-10-22T14:35:00Z"
       },
       "notifyUsers": [
         "michelle.lee@hsbc.com",
         "sarah.chen@hsbc.com",
         "david.wong@hsbc.com"
       ]
     }
     ```

3. **Portal Receives Webhook**
   - Portal webhook receiver validates HMAC signature
   - Portal confirms webhook authenticity (prevent spoofing)
   - Portal logs incoming webhook to audit trail
   - Portal responds with `200 OK` immediately (within 1 second)

4. **Portal Processes Webhook**
   - Portal extracts workflow ID: `WF-2025-10-1234`
   - Portal queries local database for matching mandate record
   - Portal updates cached workflow status:
     - `currentStage`: "Custody Setup"
     - `progressPercentage`: 75
     - `lastUpdated`: "2025-10-22T14:35:27Z"
     - `slaStatus`: "on-track"
   - Portal saves workflow history event:
     - "2025-10-22 14:35 - Compliance Approval completed by David Wong"
     - "2025-10-22 14:35 - Advanced to Custody Setup stage"

5. **Portal Generates In-App Notifications**
   - Portal creates notifications for users listed in `notifyUsers`:
     - **Michelle Lee** (Client Relations): "✅ APAC Equities Mandate advanced to Custody Setup (75% complete)"
     - **Sarah Chen** (Portfolio Director): "✅ APAC Equities Mandate approved - Custody setup in progress"
     - **David Wong** (Operations): "✅ You advanced APAC Equities Mandate to Custody Setup"
   - Notifications appear in portal notification bell icon
   - Unread notification count increments

6. **Portal Sends Email Notifications (If Enabled)**
   - Portal checks user notification preferences:
     - Michelle: Email enabled for "Workflow Advanced" events
     - Sarah: Email enabled for "Major Milestones" only
     - David: Email disabled (in-app only)
   - Portal sends email to Michelle:
     ```
     To: michelle.lee@hsbc.com
     Subject: [HSBC Portal] Mandate Onboarding Advanced - APAC Equities

     Hello Michelle,

     Good news! The mandate onboarding for ABC Corporation's APAC Equities Mandate has advanced.

     Current Status: Custody Setup (75% complete)
     Previous Stage: Compliance Approval
     Completed By: David Wong (2025-10-22 14:35)
     SLA Status: On Track (10 days remaining)

     Next Steps: Custody setup will be completed by Operations team.

     View full details in the portal:
     https://portal.hsbc.com/mandates/WF-2025-10-1234

     You can update your notification preferences here:
     https://portal.hsbc.com/settings/notifications
     ```
   - Portal sends email to Sarah (major milestone):
     ```
     To: sarah.chen@hsbc.com
     Subject: [HSBC Portal] Mandate Approved - APAC Equities (Ready Soon)

     Hi Sarah,

     The new APAC Equities Mandate for ABC Corporation has passed compliance approval and is now in custody setup.

     Expected Activation: 2025-11-01 (10 days)
     Target AUM: HKD 500M

     This will appear in your portfolio in approximately 10 days.

     View details: https://portal.hsbc.com/mandates/WF-2025-10-1234
     ```

7. **Portal Sends Mobile Push Notifications (If Enabled)**
   - For users with portal mobile app installed
   - Michelle receives push notification on mobile:
     - Title: "Mandate Onboarding Advanced"
     - Body: "APAC Equities - 75% Complete"
     - Action: Tap to open mandate details in app

8. **Portal Updates Dashboard**
   - Portal real-time dashboard refreshes workflow status card
   - If Michelle has mandate tracking dashboard open, page auto-refreshes via WebSocket
   - Progress bar animates from 60% → 75%
   - Stage indicator updates: "Compliance Approval ✅ → Custody Setup ⏳"

9. **Michelle Receives Notification**
   - Michelle sees notification bell icon turn red (1 new notification)
   - Michelle clicks notification bell
   - Portal displays notification list:
     - **New:** "✅ APAC Equities Mandate advanced to Custody Setup (75%)" - 2 min ago
     - "📄 New document uploaded for XYZ Mandate" - 1 hour ago
     - "⚠️ SLA warning for DEF Mandate" - Yesterday
   - Michelle clicks on APAC notification
   - Portal navigates to mandate detail page (Use Case 1)

10. **Michelle Takes Action**
    - Michelle reviews updated status
    - Michelle proactively emails client: "Great news - we've completed compliance approval and are setting up your custody accounts. On track for Nov 1 go-live."
    - Client appreciates proactive communication

**Alternative Flows:**

**Alt 1: Workflow Completed**
- Webhook event type: `workflow.completed`
- Portal updates status to "Active - 100%"
- Portal sends celebration notification: "🎉 APAC Equities Mandate is now ACTIVE!"
- Email includes next steps: "Your mandate is live. You can now view performance reports."

**Alt 2: Workflow Stalled**
- Webhook event type: `workflow.stalled`
- Portal receives: `currentStage`: "Compliance Approval", `stallReason`: "Missing signature", `stallDurationHours`: 72
- Portal sends alert notification: "⚠️ APAC Equities Mandate stalled for 3 days - Missing signature"
- Email includes escalation actions: "Please contact David Wong to resolve."

**Alt 3: SLA Breach Warning**
- Webhook event type: `sla.warning`
- Portal receives: `slaStatus`: "at-risk", `slaRemainingDays`: 2
- Portal sends urgent notification: "🔴 SLA Risk - APAC Equities Mandate due in 2 days!"
- Email sent to Operations Manager and Initiative Lead

**Alt 4: Document Request**
- Webhook event type: `document.requested`
- Portal receives: `requestedDocument`: "Custody Account Agreement", `requestedBy`: "David Wong", `dueDate`: "2025-10-25"
- Portal sends notification: "📄 Document requested for APAC Equities Mandate - Custody Account Agreement due by Oct 25"
- Michelle uploads document via portal (triggers Use Case 2 flow)

**Alt 5: Approval Required**
- Webhook event type: `approval.required`
- Portal receives: `approvalType`: "Compliance Review", `approver`: "david.wong@hsbc.com", `dueDate`: "2025-10-24"
- Portal sends notification to David: "⏰ Approval Required - APAC Equities Mandate (Due: Oct 24)"
- David can approve directly from email link (deep link to Appian or portal approval UI)

**Exception Flows:**

**Error 1: Invalid Webhook Signature**
- Portal receives webhook with incorrect HMAC signature
- Portal validation fails: Signature doesn't match
- Portal responds with `401 Unauthorized`
- Portal logs security alert: "Webhook authentication failed from IP x.x.x.x"
- Portal sends alert to IT security team
- Webhook is NOT processed (prevent malicious events)

**Error 2: Unrecognized Workflow ID**
- Portal receives webhook for workflow ID: `WF-2025-10-9999`
- Portal queries database: No matching mandate record found
- Portal logs warning: "Webhook received for unknown workflow WF-2025-10-9999"
- Portal responds with `200 OK` (acknowledge receipt)
- Portal does NOT create notification (workflow not tracked in portal)
- Background job flags for manual review (might be data sync issue)

**Error 3: Database Update Failure**
- Portal receives valid webhook
- Portal attempts to update cached workflow status
- Database connection fails
- Portal logs error but responds `200 OK` to Appian (prevent re-delivery)
- Portal queues webhook for retry (stored in Redis)
- Background job retries database update every 1 minute
- Eventually succeeds and processes notification

**Error 4: Email Delivery Failure**
- Portal generates email notification for Michelle
- SMTP server returns error: "Mailbox full" or "User not found"
- Portal logs email failure
- Portal still creates in-app notification (fallback)
- Portal retries email delivery 3 times over 1 hour
- If still failing, portal sends alert to IT support

**Error 5: User No Longer Exists**
- Webhook includes `notifyUsers`: ["john.old@hsbc.com"]
- Portal queries user database: User not found (employee left company)
- Portal logs warning: "Cannot notify john.old@hsbc.com - User not found"
- Portal skips notification for this user
- Portal sends notifications to other users in list
- Portal does NOT fail entire webhook processing

**Error 6: Duplicate Webhook (Idempotency)**
- Portal receives webhook for workflow advancement
- Portal processes and creates notification
- 5 minutes later, Appian re-sends identical webhook (retry mechanism)
- Portal detects duplicate: `workflowId` + `timestamp` + `eventType` combination already processed
- Portal responds `200 OK` (acknowledge)
- Portal does NOT create duplicate notification
- Portal logs: "Duplicate webhook ignored for WF-2025-10-1234"

**Error 7: Webhook Flood (Rate Limiting)**
- Appian sends 100 webhooks in 1 second (system issue or attack)
- Portal rate limiter triggers: Max 10 webhooks/second from Appian
- Portal responds `429 Too Many Requests` for excess requests
- Portal processes first 10 webhooks normally
- Portal logs alert: "Webhook rate limit exceeded from Appian"
- Portal sends alert to IT support
- Appian retries rate-limited webhooks after backoff period

**Postconditions:**
- Workflow status updated in portal database
- Notifications created for relevant users
- Email notifications sent (if enabled)
- Audit log records webhook receipt and processing
- Dashboard reflects updated workflow status

**Success Criteria:**
- Webhook processed and acknowledged within 1 second
- Database updates complete within 5 seconds
- In-app notifications appear within 10 seconds
- Email notifications sent within 30 seconds
- 99.9% webhook delivery success rate
- Zero duplicate notifications for same event
- Security: Only authentic webhooks processed

**Acceptance Criteria:**
- [ ] Webhook endpoint validates HMAC signature before processing
- [ ] Webhook responds with `200 OK` within 1 second (fast acknowledgement)
- [ ] Portal updates cached workflow status in database
- [ ] Portal creates in-app notifications for all users in `notifyUsers` list
- [ ] Portal respects user notification preferences (email on/off, mobile push on/off)
- [ ] Email notifications sent within 30 seconds with deep links to mandate details
- [ ] Mobile push notifications sent to portal mobile app users
- [ ] Dashboard real-time updates via WebSocket when workflow status changes
- [ ] Duplicate webhooks are detected and ignored (idempotency)
- [ ] Invalid signatures result in `401 Unauthorized` and security alert
- [ ] Unknown workflow IDs logged but don't break processing
- [ ] Database failures trigger retry mechanism (eventual consistency)
- [ ] Webhook processing logged in audit trail with timestamps
- [ ] Rate limiting prevents webhook flooding (max 10/second)

---

### Use Case 4: Monitor Onboarding Pipeline and Identify Bottlenecks

**Actor:** David Wong (Operations Manager)
**Goal:** Review all active mandate onboarding workflows to identify bottlenecks and SLA risks
**Frequency:** Daily (morning review), Ad-hoc (as needed)
**Priority:** High

**Preconditions:**
- David is authenticated in portal with "Operations Manager" role
- Multiple mandate onboarding workflows are in progress
- Webhook integration is operational (real-time data)

**Main Flow:**

1. **Access Pipeline Dashboard**
   - David navigates to Portal → Operations → "Mandate Onboarding Pipeline"
   - Portal displays dashboard with overview KPIs:
     - **Active Workflows:** 12
     - **Completed This Month:** 8
     - **SLA At-Risk:** 2 (🔴)
     - **Average Onboarding Time:** 22 days (target: 25 days)

2. **View Active Workflows Table**
   - Portal displays table of all active onboarding workflows:

     | Mandate Name | Client | Stage | Progress | SLA Status | Days Remaining | Assigned To | Age (Days) |
     |--------------|--------|-------|----------|------------|----------------|-------------|-----------|
     | APAC Equities - A | ABC Corp | Custody Setup | 75% | 🟢 On Track | 10 | David Wong | 20 |
     | Fixed Income - B | XYZ Ltd | Compliance | 50% | 🔴 At Risk | 2 | David Wong | 28 |
     | EMEA Bonds | DEF Inc | Documents | 25% | 🟡 Amber | 5 | Operations | 10 |
     | Global Macro | GHI Co | Request | 10% | 🟢 On Track | 25 | Michelle Lee | 3 |
     | ... | ... | ... | ... | ... | ... | ... | ... |

3. **Identify SLA Risks**
   - David notices "Fixed Income - B" with 🔴 At Risk status
   - David clicks on mandate to view details
   - Portal shows workflow is stuck at "Compliance Approval" for 7 days
   - Normal compliance approval: 2-3 days
   - Portal highlights bottleneck: "⚠️ Stage duration 3x longer than average"

4. **Drill Into Bottleneck Details**
   - Portal shows compliance approval stage detail:
     - **Assigned To:** David Wong (himself)
     - **Waiting For:** Client to re-submit corrected KYC form
     - **Last Activity:** 7 days ago - "KYC form rejected due to missing signatures"
     - **Notification Sent:** Yes (7 days ago)
     - **Follow-Up Actions:** None recorded
   - David realizes follow-up wasn't done

5. **Take Corrective Action**
   - David clicks "Send Reminder" button
   - Portal sends email to Michelle Lee (Client Relations):
     - "Urgent: Fixed Income Mandate SLA Risk - Client needs to resubmit KYC"
   - Portal creates task for Michelle: "Follow up with XYZ Ltd for corrected KYC form"
   - David adds comment in workflow: "Escalating to Michelle for urgent client follow-up"

6. **Analyze Stage Performance**
   - David clicks "Analytics" tab
   - Portal displays stage performance chart (last 30 days):

     | Stage | Avg Duration (Days) | Min | Max | Bottleneck Risk |
     |-------|---------------------|-----|-----|-----------------|
     | Request Received | 1 | 0.5 | 2 | 🟢 Low |
     | Documents Submitted | 5 | 2 | 14 | 🟡 Medium |
     | Compliance Approval | 4 | 2 | 10 | 🟡 Medium |
     | Custody Setup | 8 | 5 | 15 | 🔴 High |
     | Mandate Active | 2 | 1 | 3 | 🟢 Low |

   - David identifies "Custody Setup" as systemic bottleneck (8 days avg, some take 15)

7. **Drill Into Custody Setup Bottleneck**
   - David clicks on "Custody Setup" stage
   - Portal displays substeps and durations:
     - **Substep 1:** Custody account request submitted (1 day)
     - **Substep 2:** Custody bank processing (5 days) ⚠️ **Bottleneck**
     - **Substep 3:** Account verification (1 day)
     - **Substep 4:** Mandate activation (1 day)
   - Portal highlights: "Custody bank processing averages 5 days (external dependency)"

8. **View Workflow Aging Report**
   - David switches to "Aging Report" view
   - Portal displays workflows sorted by age:
     - "Fixed Income - B" - 28 days (🔴 Oldest, approaching SLA breach)
     - "Private Equity Fund" - 24 days (🟡 Amber)
     - "APAC Equities - A" - 20 days (🟢 On Track)
     - "EMEA Bonds" - 10 days (🟢 On Track)
     - ...

9. **Filter by Stage**
   - David clicks filter: "Show only: Compliance Approval"
   - Portal displays 3 workflows currently at Compliance stage
   - David sees average wait time: 3 days
   - David can prioritize review of these 3 mandates today

10. **Export Report for Management**
    - David clicks "Export Report" button
    - Portal generates Excel report:
      - **Summary KPIs**
      - **Active Workflows Table**
      - **Stage Performance Chart**
      - **SLA Compliance Rate**
      - **Bottleneck Analysis**
    - David emails report to Operations Director for weekly review

**Alternative Flows:**

**Alt 1: Filter by SLA Status**
- David clicks filter: "🔴 At Risk Only"
- Portal shows only 2 workflows with SLA risk
- David focuses immediate attention on these critical items

**Alt 2: Filter by Assigned User**
- David clicks filter: "Assigned To: David Wong"
- Portal shows 5 workflows currently assigned to David
- David can prioritize his own workload

**Alt 3: Historical Trend Analysis**
- David switches to "Trends" tab
- Portal displays chart: "Onboarding Volume & SLA Compliance (Last 6 Months)"
- David sees:
  - March: 10 workflows, 95% SLA compliance
  - April: 12 workflows, 90% compliance
  - May: 15 workflows, 85% compliance (volume increasing, compliance declining)
- David identifies need for additional resources or process improvement

**Alt 4: Comparison by Mandate Type**
- David switches to "By Type" view
- Portal displays average onboarding time by mandate type:
  - Equities: 18 days (🟢 Fast)
  - Fixed Income: 25 days (🟡 Medium)
  - Alternatives (PE/Hedge Funds): 35 days (🔴 Slow)
- David discusses with management: Should we set different SLAs by mandate type?

**Exception Flows:**

**Error 1: No Active Workflows**
- David opens pipeline dashboard
- Portal displays: "No active onboarding workflows at this time"
- Portal suggests: "View completed workflows" or "Historical trends"

**Error 2: Real-Time Data Unavailable**
- Appian API is down
- Portal displays cached data with warning: "⚠️ Data as of 2025-10-22 06:00 - Real-time updates unavailable"
- Portal provides "Refresh" button to retry API query
- David can still view cached pipeline, but knows it might be stale

**Error 3: Export Failure**
- David clicks "Export Report"
- Excel generation fails (server error)
- Portal displays: "❌ Export failed. Please try again."
- Portal offers alternative: "Email report when ready" (background job)

**Postconditions:**
- David has visibility into all active onboarding workflows
- SLA risks identified and communicated to Client Relations team
- Systemic bottlenecks documented for process improvement
- Management report generated for weekly review

**Success Criteria:**
- David can identify SLA risks within 30 seconds of opening dashboard
- Pipeline dashboard displays accurate real-time data (within 15 min)
- Bottleneck analysis clearly highlights stages taking longer than average
- Export report generation completes within 10 seconds

**Acceptance Criteria:**
- [ ] Dashboard displays overview KPIs: Active, Completed, At-Risk, Avg Duration
- [ ] Workflows table shows all active workflows with key columns (stage, progress, SLA, assigned to)
- [ ] SLA status uses color coding: 🟢 Green (>10 days), 🟡 Amber (3-10 days), 🔴 Red (<3 days)
- [ ] Clicking on workflow navigates to detail view (Use Case 1)
- [ ] "Send Reminder" button triggers email to Client Relations Manager
- [ ] Analytics tab displays stage performance table with avg/min/max durations
- [ ] Bottleneck detection highlights stages >2x average duration
- [ ] Filters allow viewing by: SLA status, stage, assigned user, mandate type
- [ ] Aging report sorts workflows by days in progress (oldest first)
- [ ] Export generates Excel report with summary, table, charts
- [ ] Cached data displays with warning if real-time API unavailable
- [ ] Mobile responsive design adapts dashboard to tablet/phone screens

---

### Use Case 5: Respond to Workflow Approval Request

**Actor:** David Wong (Operations Manager / Compliance Officer)
**Goal:** Approve or reject a compliance review step in mandate onboarding workflow
**Frequency:** Daily (5-10 approval requests per week)
**Priority:** High

**Preconditions:**
- David is authenticated in portal with "Approver" role
- Workflow has reached "Compliance Approval" stage in Appian
- Appian sends webhook with approval request event
- David receives notification (email or in-app)

**Main Flow:**

1. **Receive Approval Request Notification**
   - Appian workflow reaches "Compliance Approval" stage
   - Appian sends webhook: `approval.required`
   - Portal receives webhook, creates notification for David
   - Portal sends email to David:
     ```
     To: david.wong@hsbc.com
     Subject: [Action Required] Compliance Approval - APAC Equities Mandate

     Hi David,

     A new mandate onboarding requires your compliance approval.

     Mandate: APAC Equities Mandate - Class A
     Client: ABC Corporation
     Submitted By: Michelle Lee
     Due Date: 2025-10-24 (2 days)

     Review and approve here:
     https://portal.hsbc.com/approvals/WF-2025-10-1234

     Or approve directly from Appian:
     https://hsbc.appian.com/workflow/WF-2025-10-1234
     ```

2. **Navigate to Approval Page**
   - David clicks link in email
   - Portal navigates to approval page: `/approvals/WF-2025-10-1234`
   - Portal displays approval request details

3. **Review Mandate Details**
   - Portal displays mandate summary:
     - **Mandate Name:** APAC Equities Mandate - Class A
     - **Client:** ABC Corporation
     - **Asset Class:** Equities
     - **Target AUM:** HKD 500M
     - **Regulatory Jurisdiction:** Hong Kong
     - **Submitted By:** Michelle Lee (2025-10-20)
     - **Current Stage:** Compliance Approval (Pending your review)

4. **Review Documents**
   - Portal displays document checklist with download links:
     - ✅ **Investment Management Agreement (IMA)** - [Download] [Preview]
     - ✅ **KYC Documentation** - [Download] [Preview]
     - ✅ **Risk Profile Questionnaire** - [Download] [Preview]
     - ✅ **Compliance Checklist** - [Download] [Preview]
   - David clicks "Preview" on IMA
   - Portal displays inline PDF viewer with IMA document
   - David reviews key clauses

5. **Review Compliance Checklist**
   - Portal displays compliance checklist from Appian:

     | Check | Status | Notes |
     |-------|--------|-------|
     | Client KYC verified | ✅ Pass | Verified by Operations team |
     | Sanctions screening completed | ✅ Pass | No matches found |
     | AML risk assessment | ✅ Pass | Low risk classification |
     | Investment restrictions checked | ✅ Pass | No conflicts with HSBC policy |
     | Regulatory approval obtained | ✅ Pass | SFC notification filed |
     | Legal documentation complete | ⚠️ Review | Missing counter-signature on Annex B |

   - David notices issue: "Missing counter-signature on Annex B"

6. **Request Clarification**
   - David clicks "Request More Information" button
   - Portal displays comment form
   - David types: "IMA Annex B requires counter-signature from client. Please obtain and re-submit."
   - David clicks "Send Request"
   - Portal calls Appian API: `POST /workflows/WF-2025-10-1234/comments`
   - Portal sends notification to Michelle Lee:
     ```
     To: michelle.lee@hsbc.com
     Subject: [Action Required] Additional Information Needed - APAC Equities Mandate

     Hi Michelle,

     David Wong has requested additional information for the APAC Equities Mandate compliance approval.

     Comment: "IMA Annex B requires counter-signature from client. Please obtain and re-submit."

     Please provide the requested information:
     https://portal.hsbc.com/mandates/WF-2025-10-1234
     ```

7. **Michelle Responds (Later)**
   - Michelle obtains signed Annex B from client
   - Michelle uploads corrected IMA document via portal
   - Portal sends updated document to Appian
   - Appian sends webhook: "Document updated"
   - Portal sends notification to David: "APAC Equities Mandate - Updated document submitted"

8. **Review Updated Document**
   - David receives notification
   - David navigates back to approval page
   - Portal shows updated IMA with timestamp: "Updated 2025-10-23 10:00"
   - David previews updated IMA
   - David confirms counter-signature is now present
   - Compliance checklist now shows: "Legal documentation complete ✅ Pass"

9. **Approve Workflow**
   - David clicks "Approve" button
   - Portal displays confirmation dialog:
     - "Are you sure you want to approve this mandate onboarding?"
     - "This will advance the workflow to Custody Setup stage."
     - [Cancel] [Confirm Approval]
   - David clicks "Confirm Approval"

10. **Portal Submits Approval to Appian**
    - Portal calls Appian API: `POST /workflows/WF-2025-10-1234/approve`
    - Request payload:
      ```json
      {
        "action": "approve",
        "approverEmail": "david.wong@hsbc.com",
        "approvalTimestamp": "2025-10-23T11:15:00Z",
        "comments": "Compliance review completed. All documentation in order."
      }
      ```
    - Appian receives approval, advances workflow to "Custody Setup"
    - Appian sends webhook: `workflow.advanced`

11. **Receive Confirmation**
    - Portal displays success message: "✅ Approval submitted successfully. Workflow advanced to Custody Setup."
    - Portal updates workflow status in local cache
    - Portal sends notifications to Michelle and Sarah:
      ```
      To: michelle.lee@hsbc.com, sarah.chen@hsbc.com
      Subject: [HSBC Portal] Mandate Approved - APAC Equities (75% Complete)

      Great news! David Wong has approved the APAC Equities Mandate for compliance.

      Current Status: Custody Setup (75% complete)
      Expected Completion: 2025-11-01 (10 days)

      View details: https://portal.hsbc.com/mandates/WF-2025-10-1234
      ```

**Alternative Flows:**

**Alt 1: Reject Workflow**
- After reviewing documents, David identifies major compliance issue
- David clicks "Reject" button
- Portal displays rejection form:
  - **Reason:** [Dropdown: Missing Documents / Regulatory Issue / Policy Violation / Other]
  - **Comments:** [Text area]
  - **Recommended Actions:** [Text area]
- David fills form:
  - Reason: "Regulatory Issue"
  - Comments: "Client has not obtained SFC approval for cross-border transactions. Mandate cannot proceed until approval obtained."
  - Recommended Actions: "Client must apply for SFC approval under Section X. Estimated timeline: 6-8 weeks."
- David clicks "Submit Rejection"
- Portal calls Appian API: `POST /workflows/WF-2025-10-1234/reject`
- Appian workflow moves to "Rejected" status
- Portal sends notification to Michelle and Sarah with rejection details
- Michelle works with client to resolve issue, then re-submits workflow

**Alt 2: Conditional Approval**
- David identifies minor issue that doesn't block approval
- David clicks "Approve with Conditions"
- Portal displays conditional approval form:
  - **Conditions:** [Text area]
- David enters: "Approved subject to receipt of final signed IMA within 5 business days."
- Portal submits approval with conditions flag to Appian
- Workflow advances but flagged for follow-up
- Portal sets reminder for David to verify condition met within 5 days

**Alt 3: Delegate Approval**
- David is on leave but receives approval request
- David clicks "Delegate" button
- Portal displays delegation form:
  - **Delegate To:** [Lookup field: Compliance Officers]
  - **Reason:** [Text area]
- David selects: "Richard Tan (Deputy Compliance Officer)"
- David enters reason: "I'm on leave Oct 23-27. Richard will handle approvals during this period."
- Portal calls Appian API to reassign workflow
- Appian sends approval notification to Richard instead

**Alt 4: Bulk Approval**
- David has 5 pending approvals in queue
- David navigates to "My Approvals" dashboard
- Portal displays table of pending approvals
- David selects 3 low-risk mandates (checkboxes)
- David clicks "Bulk Approve" button
- Portal submits approvals for all 3 workflows simultaneously
- Portal displays confirmation: "✅ 3 workflows approved successfully"

**Exception Flows:**

**Error 1: Appian API Down**
- David clicks "Approve" button
- Portal attempts to call Appian API
- API request times out after 10 seconds
- Portal displays error: "❌ Unable to submit approval - Appian system unavailable"
- Portal offers options:
  - "Retry" - Attempt API call again
  - "Approve in Appian Directly" - Deep link to Appian UI
  - "Remind Me Later" - Portal will send reminder in 1 hour
- David selects "Approve in Appian Directly"
- Portal opens Appian workflow in new tab (SSO)
- David approves directly in Appian
- Appian sends webhook to portal confirming approval
- Portal syncs status

**Error 2: Document Preview Failure**
- David clicks "Preview" on IMA document
- PDF viewer fails to load (corrupt file or unsupported format)
- Portal displays error: "❌ Unable to preview document"
- Portal offers "Download" button as fallback
- David downloads document and opens in Adobe Reader

**Error 3: Insufficient Permissions**
- David attempts to approve mandate outside his jurisdiction (different region)
- Portal calls Appian API with approval request
- Appian responds: "403 Forbidden - User not authorized to approve this workflow"
- Portal displays error: "❌ You don't have permission to approve this mandate (EMEA region)"
- Portal suggests: "Please contact Sarah Chen (EMEA Compliance) to approve."

**Error 4: Workflow Already Approved**
- David clicks "Approve" button
- Meanwhile, another approver (Richard Tan) approved the same workflow 1 minute ago
- Appian responds: "Conflict - Workflow already approved by Richard Tan"
- Portal displays: "✅ This workflow has already been approved by Richard Tan (2025-10-23 11:14)"
- Portal updates cached status
- No duplicate approval submitted

**Error 5: Document Missing**
- David clicks "Preview" on KYC document
- Portal attempts to fetch document from storage
- Document not found (deleted or moved)
- Portal displays: "⚠️ Document not available - Please contact Operations"
- David cannot complete approval without reviewing document
- David clicks "Request More Information" to alert Michelle

**Postconditions:**
- Workflow approval submitted to Appian
- Workflow advances to next stage (Custody Setup)
- Approval recorded in audit log
- Notifications sent to relevant users
- David's approval queue updated (item removed)

**Success Criteria:**
- David can review and approve workflow within 5 minutes
- Document preview loads within 3 seconds
- Approval submission completes within 5 seconds
- Confirmation notification sent within 30 seconds

**Acceptance Criteria:**
- [ ] Approval page displays mandate details and document checklist
- [ ] Inline PDF viewer allows previewing documents without download
- [ ] "Request More Information" sends notification to workflow submitter
- [ ] "Approve" button submits approval to Appian API
- [ ] "Reject" button displays rejection form with reason and comments
- [ ] Conditional approval allows specifying approval conditions
- [ ] Delegate approval reassigns workflow to another approver
- [ ] Success confirmation displays and navigates to workflow detail page
- [ ] Email notifications sent to relevant users upon approval/rejection
- [ ] Error messages are user-friendly and suggest corrective actions
- [ ] "Approve in Appian" deep link opens Appian workflow (SSO)
- [ ] Audit log records approval action with timestamp and approver
- [ ] Bulk approval allows approving multiple workflows simultaneously

---

## Integration Method

### MVP Implementation: Webhook + API (Hybrid)

#### Architecture Overview

```
┌─────────────────┐          Webhooks           ┌─────────────────┐
│                 │ ────────────────────────────>│                 │
│  Appian BPM     │                              │  Client Portal  │
│                 │<────────────────────────────│                 │
└─────────────────┘       REST API Calls        └─────────────────┘
       │                                                  │
       │                                                  │
       ▼                                                  ▼
┌─────────────────┐                              ┌─────────────────┐
│ Appian Database │                              │ Portal Database │
│ (Workflow State)│                              │ (Cached Status) │
└─────────────────┘                              └─────────────────┘
```

#### Component 1: Webhook Receiver (Real-Time Events)

**Purpose:** Receive real-time notifications from Appian when workflow events occur

**Webhook Endpoint:** `https://portal.hsbc.com/api/webhooks/appian`

**Authentication:** HMAC SHA-256 signature in `X-Appian-Signature` header

**Event Types Supported:**

| Event Type | Description | Trigger Condition |
|------------|-------------|-------------------|
| `workflow.started` | New workflow initiated | Workflow created in Appian |
| `workflow.advanced` | Workflow moved to next stage | Stage completion/approval |
| `workflow.completed` | Workflow fully completed | Final stage reached |
| `workflow.stalled` | Workflow stuck at stage | No activity for >48 hours |
| `approval.required` | Approval request triggered | Workflow awaiting approval |
| `approval.completed` | Approval action taken | Approver approved/rejected |
| `document.uploaded` | New document added | Document attached to workflow |
| `document.requested` | Document request sent | Workflow requires document |
| `sla.warning` | SLA breach risk | <5 days to SLA deadline |
| `sla.breached` | SLA deadline missed | Workflow exceeded SLA |
| `comment.added` | Comment posted | User added workflow comment |
| `assignment.changed` | Workflow reassigned | Assignee changed |

**Webhook Payload Example:**

```json
{
  "eventType": "workflow.advanced",
  "eventId": "evt_abc123",
  "timestamp": "2025-10-22T14:35:27Z",
  "workflowId": "WF-2025-10-1234",
  "workflowName": "Mandate Onboarding: APAC Equities Mandate - Class A",
  "workflowType": "mandate_onboarding",
  "clientId": "CLIENT-12345",
  "clientName": "ABC Corporation",
  "previousStage": "Compliance Approval",
  "currentStage": "Custody Setup",
  "progressPercentage": 75,
  "slaStatus": "on-track",
  "slaRemainingDays": 10,
  "slaTargetDate": "2025-11-01",
  "assignedTo": {
    "userId": "user_david_wong",
    "name": "David Wong",
    "email": "david.wong@hsbc.com",
    "role": "Operations Manager"
  },
  "completedBy": {
    "userId": "user_david_wong",
    "name": "David Wong",
    "email": "david.wong@hsbc.com",
    "role": "Operations Manager",
    "timestamp": "2025-10-22T14:35:00Z"
  },
  "notifyUsers": [
    "michelle.lee@hsbc.com",
    "sarah.chen@hsbc.com",
    "david.wong@hsbc.com"
  ],
  "metadata": {
    "assetClass": "Equities",
    "targetAUM": 500000000,
    "currency": "HKD",
    "regulatoryJurisdiction": "Hong Kong"
  }
}
```

**Webhook Processing Flow:**

1. **Receive & Validate**
   - Portal receives POST request to `/api/webhooks/appian`
   - Extract `X-Appian-Signature` header
   - Compute HMAC SHA-256 of request body using shared secret
   - Compare computed signature with header signature
   - If mismatch: Respond `401 Unauthorized`, log security alert
   - If match: Proceed to processing

2. **Acknowledge Immediately**
   - Respond `200 OK` within 1 second (fast acknowledgement)
   - Prevents Appian from retrying due to timeout
   - Actual processing happens asynchronously

3. **Parse & Process**
   - Parse JSON payload
   - Extract `workflowId` and `eventType`
   - Query portal database for matching mandate record
   - If not found: Log warning, skip notification (workflow not tracked in portal)
   - If found: Update cached workflow status

4. **Update Cache**
   - Update mandate record in portal database:
     - `currentStage`
     - `progressPercentage`
     - `slaStatus`
     - `lastUpdated`
   - Insert workflow history event
   - Update real-time dashboard (via WebSocket push)

5. **Generate Notifications**
   - For each user in `notifyUsers`:
     - Create in-app notification
     - Check user notification preferences
     - Send email if enabled
     - Send mobile push if enabled
   - Handle failures gracefully (email bounce → log, continue)

6. **Idempotency Check**
   - Store processed webhook IDs in cache (Redis) for 24 hours
   - Key: `webhook:${eventId}`
   - Before processing, check if key exists
   - If exists: Skip processing (duplicate webhook), respond `200 OK`
   - If not exists: Process and store key

**Error Handling:**

- **Invalid Signature:** Respond `401`, log security alert, send to IT security team
- **Unrecognized Workflow:** Log warning, respond `200 OK`, skip notifications
- **Database Error:** Respond `200 OK`, queue for retry (Redis), background job retries
- **Email Failure:** Log error, continue processing (in-app notification still created)
- **Rate Limit Exceeded:** Respond `429 Too Many Requests`, Appian retries with backoff

---

#### Component 2: REST API Client (On-Demand Queries)

**Purpose:** Fetch detailed workflow data on-demand when user navigates to workflow detail page

**Appian API Base URL:** `https://hsbc.appian.com/api/v1` (to be confirmed)

**Authentication:** OAuth 2.0 Bearer Token (service account)

**API Endpoints Used:**

| Endpoint | Method | Purpose | Frequency |
|----------|--------|---------|-----------|
| `/workflows/{workflowId}` | GET | Fetch full workflow details | On-demand (user clicks) |
| `/workflows/{workflowId}/history` | GET | Fetch workflow history/audit trail | On-demand (user clicks) |
| `/workflows/{workflowId}/documents` | GET | List attached documents | On-demand (user clicks) |
| `/workflows/{workflowId}/comments` | GET | Fetch workflow comments | On-demand (user clicks) |
| `/workflows` | POST | Create new workflow | On workflow initiation |
| `/workflows/{workflowId}/approve` | POST | Submit approval action | On approval |
| `/workflows/{workflowId}/reject` | POST | Submit rejection | On rejection |
| `/workflows/{workflowId}/comments` | POST | Add comment | On comment submission |
| `/workflows/{workflowId}/documents` | POST | Upload document | On document upload |
| `/workflows` | GET | List all workflows (for sync) | Background job (every 15 min) |

**Example: Fetch Workflow Details**

**Request:**
```http
GET https://hsbc.appian.com/api/v1/workflows/WF-2025-10-1234
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Accept: application/json
```

**Response:**
```json
{
  "workflowId": "WF-2025-10-1234",
  "workflowName": "Mandate Onboarding: APAC Equities Mandate - Class A",
  "workflowType": "mandate_onboarding",
  "status": "in-progress",
  "currentStage": {
    "stageId": "custody-setup",
    "stageName": "Custody Setup",
    "stageOrder": 4,
    "totalStages": 5,
    "progressPercentage": 75,
    "assignedTo": {
      "userId": "user_david_wong",
      "name": "David Wong",
      "email": "david.wong@hsbc.com"
    },
    "startedAt": "2025-10-22T14:35:27Z",
    "durationHours": 12,
    "averageDurationHours": 48,
    "status": "in-progress"
  },
  "stages": [
    {
      "stageId": "request-received",
      "stageName": "Request Received",
      "stageOrder": 1,
      "status": "completed",
      "startedAt": "2025-10-01T09:00:00Z",
      "completedAt": "2025-10-01T10:30:00Z",
      "durationHours": 1.5,
      "completedBy": "Michelle Lee"
    },
    {
      "stageId": "documents-submitted",
      "stageName": "Documents Submitted",
      "stageOrder": 2,
      "status": "completed",
      "startedAt": "2025-10-01T10:30:00Z",
      "completedAt": "2025-10-08T16:00:00Z",
      "durationHours": 173.5,
      "completedBy": "Michelle Lee"
    },
    {
      "stageId": "compliance-approval",
      "stageName": "Compliance Approval",
      "stageOrder": 3,
      "status": "completed",
      "startedAt": "2025-10-08T16:00:00Z",
      "completedAt": "2025-10-22T14:35:00Z",
      "durationHours": 334.6,
      "completedBy": "David Wong"
    },
    {
      "stageId": "custody-setup",
      "stageName": "Custody Setup",
      "stageOrder": 4,
      "status": "in-progress",
      "startedAt": "2025-10-22T14:35:27Z",
      "completedAt": null,
      "durationHours": 12,
      "assignedTo": "David Wong"
    },
    {
      "stageId": "mandate-active",
      "stageName": "Mandate Active",
      "stageOrder": 5,
      "status": "pending",
      "startedAt": null,
      "completedAt": null
    }
  ],
  "sla": {
    "targetBusinessDays": 30,
    "targetDate": "2025-11-01",
    "remainingDays": 10,
    "status": "on-track",
    "businessDaysElapsed": 20,
    "calendarDaysElapsed": 22
  },
  "client": {
    "clientId": "CLIENT-12345",
    "clientName": "ABC Corporation",
    "clientType": "Institutional"
  },
  "mandate": {
    "mandateName": "APAC Equities Mandate - Class A",
    "assetClass": "Equities",
    "strategy": "APAC Growth",
    "mandateType": "Segregated",
    "targetAUM": 500000000,
    "currency": "HKD",
    "expectedStartDate": "2025-11-15",
    "regulatoryJurisdiction": "Hong Kong"
  },
  "contacts": {
    "portfolioManager": {
      "userId": "user_sarah_chen",
      "name": "Sarah Chen",
      "email": "sarah.chen@hsbc.com"
    },
    "operationsManager": {
      "userId": "user_david_wong",
      "name": "David Wong",
      "email": "david.wong@hsbc.com"
    },
    "clientRelations": {
      "userId": "user_michelle_lee",
      "name": "Michelle Lee",
      "email": "michelle.lee@hsbc.com"
    },
    "clientContact": {
      "name": "John Smith",
      "email": "john.smith@client.com",
      "phone": "+852-1234-5678"
    }
  },
  "documents": [
    {
      "documentId": "doc_ima_001",
      "documentName": "Investment Management Agreement (IMA)",
      "documentType": "IMA",
      "uploadedBy": "Michelle Lee",
      "uploadedAt": "2025-10-01T10:00:00Z",
      "fileSize": 2457600,
      "mimeType": "application/pdf",
      "downloadUrl": "https://hsbc.appian.com/api/v1/documents/doc_ima_001"
    },
    {
      "documentId": "doc_kyc_001",
      "documentName": "KYC Documentation",
      "documentType": "KYC",
      "uploadedBy": "Michelle Lee",
      "uploadedAt": "2025-10-01T10:05:00Z",
      "fileSize": 1887436,
      "mimeType": "application/pdf",
      "downloadUrl": "https://hsbc.appian.com/api/v1/documents/doc_kyc_001"
    }
  ],
  "createdAt": "2025-10-01T09:00:00Z",
  "createdBy": "Michelle Lee",
  "lastUpdated": "2025-10-22T14:35:27Z",
  "lastUpdatedBy": "System (Workflow Engine)"
}
```

**Example: Create New Workflow**

**Request:**
```http
POST https://hsbc.appian.com/api/v1/workflows
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "workflowType": "mandate_onboarding",
  "mandateName": "APAC Equities Mandate - Class A",
  "clientId": "CLIENT-12345",
  "assetClass": "Equities",
  "strategy": "APAC Growth",
  "mandateType": "Segregated",
  "targetAUM": 500000000,
  "currency": "HKD",
  "expectedStartDate": "2025-11-15",
  "regulatoryJurisdiction": "Hong Kong",
  "slaBusinessDays": 30,
  "contacts": {
    "portfolioManager": "sarah.chen@hsbc.com",
    "operationsManager": "david.wong@hsbc.com",
    "clientRelations": "michelle.lee@hsbc.com",
    "clientContact": "john.smith@client.com"
  },
  "documents": [
    {
      "name": "IMA.pdf",
      "type": "IMA",
      "url": "https://portal.hsbc.com/api/documents/temp_123"
    },
    {
      "name": "KYC.pdf",
      "type": "KYC",
      "url": "https://portal.hsbc.com/api/documents/temp_124"
    }
  ],
  "createdBy": "michelle.lee@hsbc.com"
}
```

**Response:**
```json
{
  "workflowId": "WF-2025-10-1234",
  "status": "created",
  "message": "Workflow created successfully",
  "targetCompletionDate": "2025-11-22",
  "webhookUrl": "https://portal.hsbc.com/api/webhooks/appian",
  "createdAt": "2025-10-23T09:00:00Z"
}
```

**Example: Submit Approval**

**Request:**
```http
POST https://hsbc.appian.com/api/v1/workflows/WF-2025-10-1234/approve
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "approverEmail": "david.wong@hsbc.com",
  "action": "approve",
  "comments": "Compliance review completed. All documentation in order.",
  "approvedAt": "2025-10-23T11:15:00Z"
}
```

**Response:**
```json
{
  "workflowId": "WF-2025-10-1234",
  "status": "approved",
  "message": "Approval submitted successfully",
  "currentStage": "Custody Setup",
  "progressPercentage": 75,
  "nextStageAssignee": "david.wong@hsbc.com",
  "approvedAt": "2025-10-23T11:15:00Z"
}
```

---

#### Component 3: Custom Portal UI

**Dashboard Views:**

1. **Onboarding Pipeline Dashboard** (Operations view)
   - Table of all active workflows
   - Filters: Stage, SLA Status, Assigned To, Mandate Type
   - KPIs: Active Workflows, Completed This Month, SLA At-Risk, Avg Duration
   - Export to Excel

2. **My Workflows** (Client Relations view)
   - Table of workflows assigned to current user or their clients
   - Quick status overview
   - "Initiate New Onboarding" button

3. **Workflow Detail Page**
   - 5-step progress tracker (visual)
   - Document checklist
   - SLA timer with color coding
   - Workflow history timeline
   - Comment thread
   - Action buttons (Approve/Reject/Comment/Upload Document)
   - "View in Appian" deep link for power users

4. **My Approvals Queue** (Approver view)
   - Table of pending approval requests
   - Due date sorting
   - Bulk approval capability
   - Inline document preview

**Real-Time Updates:**

- WebSocket connection for dashboard real-time refresh
- When webhook received, portal pushes update to connected clients
- Dashboard auto-refreshes without page reload

---

## Data Requirements

### Workflow Data (Cached in Portal)

Portal caches essential workflow data for fast display and offline resilience.

| Data Field | Data Type | Update Frequency | Retention | Source | Priority |
|------------|-----------|------------------|-----------|--------|----------|
| Workflow ID | String | Once (creation) | Permanent | Appian API | Critical |
| Workflow Name | String | Once (creation) | Permanent | Appian API | Critical |
| Client ID | String | Once (creation) | Permanent | MS Dynamics / Appian | Critical |
| Client Name | String | Once (creation) | Permanent | MS Dynamics / Appian | Critical |
| Current Stage | String | Real-time (webhook) | Permanent | Appian Webhook | Critical |
| Progress Percentage | Integer | Real-time (webhook) | Permanent | Appian Webhook | Critical |
| SLA Status | Enum | Real-time (webhook) | Permanent | Appian Webhook | Critical |
| SLA Target Date | Date | Once (creation) | Permanent | Appian API | Critical |
| SLA Remaining Days | Integer | Real-time (webhook) | Permanent | Appian Webhook | Critical |
| Assigned To | String | Real-time (webhook) | Permanent | Appian Webhook | High |
| Document Checklist | JSON Array | On-demand (API) | Permanent | Appian API | High |
| Workflow History | JSON Array | On-demand (API) | Permanent | Appian API | Medium |
| Stage Durations | JSON Object | On-demand (API) | Permanent | Appian API | Medium |
| Comments | JSON Array | On-demand (API) | Permanent | Appian API | Medium |
| Mandate Details | JSON Object | Once (creation) | Permanent | Appian API | High |

**Retention Policy:**
- **Active Workflows:** Cached indefinitely (updated real-time)
- **Completed Workflows:** Cached for 2 years (compliance)
- **Workflow History:** Retained permanently (audit trail)
- **Webhook Events:** Logged for 90 days (debugging)

**Data Volume Estimates:**
- **Active Workflows:** 20-50 at any given time
- **New Workflows per Month:** 15-25
- **Completed Workflows per Year:** 200-300
- **Webhook Events per Day:** 50-100
- **API Queries per Day:** 200-500 (user-driven)

---

## Non-Functional Requirements

### Performance Requirements

| Requirement | Target | Measurement |
|-------------|--------|-------------|
| **Webhook Acknowledgement** | < 1 second | Time to respond `200 OK` |
| **Webhook Processing** | < 5 seconds | Time to update cache and generate notifications |
| **Workflow Detail Page Load** | < 2 seconds | Time to display workflow detail page |
| **API Query Response** | < 3 seconds | Appian API response time (p95) |
| **Dashboard Load** | < 3 seconds | Time to display onboarding pipeline dashboard |
| **Real-Time Update Latency** | < 10 seconds | Time from webhook receipt to UI update |
| **Document Preview Load** | < 5 seconds | Time to display inline PDF preview |

### Reliability Requirements

| Requirement | Target | Measurement |
|-------------|--------|-------------|
| **Webhook Delivery Success Rate** | > 99.5% | Webhooks acknowledged / webhooks sent |
| **API Availability** | > 99.0% | Appian API uptime (HSBC responsibility) |
| **Portal Uptime** | > 99.9% | Portal webhook endpoint availability |
| **Data Synchronization Accuracy** | > 99.9% | Cached data matches Appian source |
| **Notification Delivery Rate** | > 98% | Emails delivered / emails sent |

**Failure Handling:**

- **Webhook Delivery Failure:** Appian retries with exponential backoff (1min, 5min, 15min)
- **API Query Failure:** Portal displays cached data with staleness warning
- **Database Failure:** Portal queues webhook for retry (Redis), background job retries every 1 minute
- **Email Delivery Failure:** Portal retries 3 times over 1 hour, logs failure, creates in-app notification

**Backup Data Sync:**

- Background job polls Appian API every 15 minutes to fetch all workflows
- Compares with cached data, identifies discrepancies
- Updates cache to match Appian source of truth
- Ensures eventual consistency even if webhooks missed

### Security Requirements

| Requirement | Implementation |
|-------------|----------------|
| **Webhook Authentication** | HMAC SHA-256 signature validation (shared secret) |
| **API Authentication** | OAuth 2.0 Bearer Token (service account) |
| **Token Refresh** | Automatic token refresh before expiry (OAuth refresh token) |
| **HTTPS Encryption** | TLS 1.3 for all API and webhook traffic |
| **Role-Based Access Control (RBAC)** | Portal enforces viewing/approving permissions based on user role |
| **Audit Logging** | All webhook events, API calls, approval actions logged with timestamp and user |
| **Secrets Management** | Appian API credentials stored in GCP Secret Manager (not in code) |
| **Rate Limiting** | Max 10 webhooks/second from Appian to prevent flooding |
| **IP Whitelisting** | Appian webhook endpoint only accepts requests from HSBC internal IPs |

**Data Privacy:**

- Workflow data contains PII (client names, contact info)
- Portal database encrypted at rest (GCP Cloud SQL encryption)
- Data access logged for compliance audit trail
- GDPR/PDPA compliance for client data retention

---

## Open Questions

### Critical (Required for MVP Planning)

#### 1. Appian API Access

**Question:** Does HSBC have access to Appian REST APIs, or only UI-based access?

**Context:** The recommended hybrid approach depends on API availability. If APIs are not available or require custom development by Appian vendor, we may need to fall back to iframe embedding or negotiate API enablement.

**Impact:**
- If **No API access**: Must use iframe embedding (Option 1) or negotiate API development
- If **Limited API access**: May need to adjust scope (e.g., read-only API, no write operations)
- If **Full API access**: Can proceed with hybrid approach as designed

**Owner:** Wilson TAI (Lead Solution Architect) / HSBC Appian Team
**Decision Needed By:** Week 1
**Recommendation:** Schedule discovery call with Appian vendor to confirm API availability, documentation, and authentication method.

---

#### 2. Appian Webhook Support

**Question:** Does Appian support outbound webhooks for workflow events?

**Context:** Real-time notifications are a core value proposition. Webhooks enable instant portal updates without polling. If webhooks are not supported, we need alternative (polling every 5-15 minutes, which is less responsive).

**Impact:**
- If **Webhooks supported**: Real-time updates (<10 seconds)
- If **No webhooks**: Polling approach (updates every 5-15 min), less responsive UX

**Owner:** Wilson TAI / HSBC Appian Team
**Decision Needed By:** Week 1
**Recommendation:** Confirm webhook support, configuration steps, authentication method, and event types available.

---

#### 3. SSO Integration Method

**Question:** How will users authenticate to Appian through the portal? SAML SSO, OAuth, or other?

**Context:** If portal provides deep links to Appian ("View in Appian" button), users should not be prompted for separate login. Need seamless SSO flow.

**Impact:**
- If **SAML SSO configured**: Seamless deep linking possible
- If **No SSO**: Users must log in separately to Appian (poor UX)

**Owner:** HSBC IT Security / Identity & Access Management Team
**Decision Needed By:** Week 2
**Recommendation:** Confirm SSO method (SAML vs OAuth), obtain configuration details, and test SSO flow.

---

#### 4. Workflow Initiation from Portal

**Question:** Should portal users be able to initiate new workflows via portal UI, or only track existing workflows?

**Context:** Use Case 2 assumes portal can trigger workflow creation. If not supported, Michelle must log into Appian to start workflows, reducing portal value.

**Impact:**
- If **Yes (write API supported)**: Full self-service onboarding (high value)
- If **No (read-only API)**: Portal is view-only, must initiate in Appian (lower value)

**Owner:** HSBC Operations Team / Appian Team
**Decision Needed By:** Week 2
**Recommendation:** Confirm if write operations (create workflow, upload documents, submit comments) are in MVP scope.

---

#### 5. Appian Licensing Costs

**Question:** What are the per-user licensing costs for Appian, and do we have sufficient licenses for all portal users?

**Context:** Hybrid approach reduces license requirements (only power users need Appian licenses). Need to understand cost implications.

**Impact:**
- If **Limited licenses available**: Hybrid approach saves costs (fewer licenses needed)
- If **Licenses expensive**: Strengthens business case for custom UI
- If **Unlimited licenses**: Iframe embedding may be simpler (but still has UX downsides)

**Owner:** HSBC Procurement / Finance Team
**Decision Needed By:** Week 2
**Recommendation:** Obtain Appian licensing agreement, understand per-user costs, and confirm how many licenses are available.

---

### Important (Required for Detailed Design)

#### 6. Workflow Schema and Fields

**Question:** What is the complete schema for mandate onboarding workflows in Appian? What fields are required vs optional?

**Context:** Need full field list to design portal UI forms, validation rules, and API payloads.

**Impact:** Affects form design, validation logic, and API integration testing.

**Owner:** HSBC Appian Team / Business Analyst
**Decision Needed By:** Month 1
**Recommendation:** Request Appian workflow schema documentation, including field names, data types, validation rules, and dropdown options.

---

#### 7. Workflow Stage Definitions

**Question:** What are the exact stage names, stage order, and stage completion criteria for mandate onboarding workflows?

**Context:** Use cases assume 5 stages (Request → Documents → Approval → Setup → Active). Need to confirm actual stage definitions in Appian.

**Impact:** Affects progress tracker UI design and webhook processing logic.

**Owner:** HSBC Operations Team / Appian Team
**Decision Needed By:** Month 1
**Recommendation:** Document all workflow stages with definitions, typical durations, and completion criteria.

---

#### 8. Document Types and Validation

**Question:** What document types are required for mandate onboarding, and what validation rules apply (file size, format, etc.)?

**Context:** Use Case 2 assumes documents are uploaded during workflow initiation. Need to understand document requirements for validation logic.

**Impact:** Affects document upload UI, file validation rules, and document checklist design.

**Owner:** HSBC Operations Team / Compliance Team
**Decision Needed By:** Month 1
**Recommendation:** Provide list of required document types, allowed file formats (PDF only?), size limits, and naming conventions.

---

#### 9. Approval Workflow Details

**Question:** How does the approval workflow work in Appian? Single approver vs multi-level approval? Can approvals be delegated?

**Context:** Use Case 5 assumes simple approve/reject action. Need to confirm if approval workflows are more complex (e.g., requires 2 approvers, escalation rules).

**Impact:** Affects approval UI design and API integration complexity.

**Owner:** HSBC Operations Team / Compliance Team
**Decision Needed By:** Month 1
**Recommendation:** Document approval workflow rules, including multi-level approvals, delegation process, and escalation triggers.

---

#### 10. SLA Calculation Rules

**Question:** How are SLAs calculated in Appian? Business days only? Which holidays are excluded?

**Context:** Portal needs to display accurate SLA countdown timers. Need to match Appian's SLA calculation logic.

**Impact:** Affects SLA timer display and SLA risk alerts.

**Owner:** HSBC Operations Team / Appian Team
**Decision Needed By:** Month 1
**Recommendation:** Obtain SLA calculation rules, including business day definition, holiday calendar, and SLA start/end triggers.

---

#### 11. Notification Preferences

**Question:** How should users control notification preferences? Email on/off? Push notifications? Which events trigger notifications?

**Context:** Use Case 3 assumes users can configure notification preferences. Need to define granularity (all events vs selective events).

**Impact:** Affects notification settings UI and notification delivery logic.

**Owner:** HSBC UX Team / Product Team
**Decision Needed By:** Month 1
**Recommendation:** Define notification preference options (all events vs per-event type) and default settings for new users.

---

#### 12. Error Handling for API Failures

**Question:** If Appian API is down, should portal queue write operations for retry, or require user to retry manually?

**Context:** Use cases show error messages when API is down. Need to decide if portal should automatically retry failed operations.

**Impact:** Affects error handling logic and user experience during outages.

**Owner:** HSBC IT Architecture Team
**Decision Needed By:** Month 1
**Recommendation:** Define retry policy (automatic with backoff vs manual retry) and user messaging during API outages.

---

#### 13. Historical Data Migration

**Question:** Should portal display historical completed workflows from before portal go-live, or only new workflows created after go-live?

**Context:** Operations team may want to reference historical onboarding timelines. Need to decide if we backfill historical data.

**Impact:** Affects initial data migration effort and portal database size.

**Owner:** HSBC Operations Team / Product Team
**Decision Needed By:** Month 1
**Recommendation:** Decide on historical data scope (last 6 months? last 12 months? or none) and migration process.

---

### Nice to Have (Can Be Deferred)

#### 14. Mobile App Support

**Question:** Should portal have a dedicated mobile app (iOS/Android) with push notifications, or is mobile web sufficient?

**Context:** Client Relations Managers are often mobile and may want mobile app experience.

**Impact:** Affects mobile development scope and push notification implementation.

**Owner:** HSBC Product Team / UX Team
**Decision Needed By:** Month 2
**Recommendation:** Defer mobile app to post-MVP. MVP uses mobile-responsive web design only.

---

#### 15. Advanced Analytics

**Question:** What analytics and reporting features are needed post-MVP (e.g., trend analysis, bottleneck heatmaps, SLA compliance dashboards)?

**Context:** Use Case 4 shows basic pipeline dashboard. Advanced analytics could provide more insights.

**Impact:** Affects post-MVP roadmap and data warehouse requirements.

**Owner:** HSBC Operations Team / BI Team
**Decision Needed By:** Month 3
**Recommendation:** Defer advanced analytics to post-MVP Phase 2. MVP includes basic pipeline table and filters only.

---

#### 16. Integration with Document Signing

**Question:** Should portal integrate with document signing platforms (DocuSign, Adobe Sign) for IMA signature workflows?

**Context:** Currently, IMA documents are signed offline and uploaded. Document signing integration could streamline process.

**Impact:** Affects post-MVP roadmap and integration complexity.

**Owner:** HSBC Operations Team / Legal Team
**Decision Needed By:** Month 3
**Recommendation:** Defer document signing integration to post-MVP. MVP uses manual document upload.

---

#### 17. Bulk Onboarding for Large Clients

**Question:** Should portal support bulk workflow initiation (e.g., upload CSV to create 10 mandates at once)?

**Context:** Some large clients onboard multiple mandates simultaneously. Bulk initiation could save time.

**Impact:** Affects post-MVP roadmap and API batch operation support.

**Owner:** HSBC Client Relations Team
**Decision Needed By:** Month 3
**Recommendation:** Defer bulk onboarding to post-MVP. MVP uses single workflow initiation only.

---

#### 18. Chatbot for Status Inquiries

**Question:** Should portal include a chatbot (AI-powered) for answering client questions about onboarding status?

**Context:** Chatbot could reduce Client Relations workload by answering common "where is my onboarding?" questions.

**Impact:** Affects post-MVP roadmap and AI/NLP development effort.

**Owner:** HSBC Product Team / AI Team
**Decision Needed By:** Month 3
**Recommendation:** Defer chatbot to post-MVP Phase 3. MVP uses traditional UI only.

---

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| **Appian APIs not available** | Medium | High | Conduct early API discovery call with Appian vendor. If APIs unavailable, negotiate enablement or fall back to iframe embedding. |
| **Webhook support not available** | Medium | Medium | Confirm webhook support in Week 1. If unavailable, implement polling approach (API query every 5-15 min) with performance implications. |
| **SSO not configured** | Low | Medium | Engage HSBC IT Security early to configure SAML SSO. If delayed, implement temporary separate login with warning message. |
| **Appian licensing costs too high** | Low | Medium | Validate licensing costs in Week 2. If prohibitive, strengthen business case for custom UI (hybrid approach reduces license needs). |
| **Workflow schema more complex than expected** | Medium | Medium | Request detailed Appian workflow schema in Month 1. Build flexible data model to accommodate schema changes. |
| **API rate limits too restrictive** | Low | Low | Confirm API rate limits with Appian team. Implement caching and batch operations to minimize API calls. |
| **Document upload size limits** | Low | Low | Confirm document size limits with Appian team. Implement portal-side validation to reject oversized files before API call. |
| **Webhook authentication complexity** | Low | Low | Request webhook authentication documentation from Appian. Implement HMAC signature validation with robust error handling. |
| **Data synchronization issues** | Medium | Medium | Implement backup polling job (every 15 min) to detect and correct cache discrepancies. Log all sync errors for investigation. |
| **User adoption resistance** | Medium | Medium | Conduct user training sessions before go-live. Provide "View in Appian" fallback for users preferring native Appian UI. |

---

## Dependencies

| Dependency | Description | Owner | Status | Deadline |
|------------|-------------|-------|--------|----------|
| **Appian API Access** | REST API credentials and documentation | HSBC Appian Team | Pending | Week 1 |
| **Webhook Configuration** | Webhook endpoint registration in Appian | HSBC Appian Team | Pending | Week 2 |
| **SSO Configuration** | SAML SSO between portal and Appian | HSBC IT Security | Pending | Week 3 |
| **Service Account** | Dedicated service account for API authentication | HSBC IT Security | Pending | Week 2 |
| **Workflow Schema** | Complete workflow field definitions | HSBC Business Analyst | Pending | Month 1 |
| **Document Storage** | GCP Cloud Storage for document uploads | HSBC IT Infrastructure | Pending | Month 1 |
| **Email Infrastructure** | SMTP server for notification emails | HSBC IT Infrastructure | Available | - |
| **WebSocket Infrastructure** | Real-time dashboard updates | HSBC IT Infrastructure | Pending | Month 2 |

---

## Success Criteria

### MVP Success Criteria (Q4 2025)

**Functional Success:**
- [ ] Portal displays real-time status of all active mandate onboarding workflows
- [ ] Client Relations can initiate new workflows from portal (no Appian login required)
- [ ] Webhooks deliver workflow updates within 10 seconds (99% of time)
- [ ] Users receive in-app and email notifications for workflow events
- [ ] Operations Manager can view pipeline dashboard and identify SLA risks
- [ ] Approvers can approve/reject workflows from portal
- [ ] "View in Appian" deep link works with SSO (no separate login)

**Performance Success:**
- [ ] Webhook acknowledgement < 1 second (99% of requests)
- [ ] Workflow detail page loads < 2 seconds (95% of requests)
- [ ] API queries complete < 3 seconds (95% of requests)
- [ ] Dashboard loads < 3 seconds (95% of requests)

**Reliability Success:**
- [ ] Webhook delivery success rate > 99.5%
- [ ] Data synchronization accuracy > 99.9% (cached vs Appian)
- [ ] Portal uptime > 99.9%
- [ ] Email notification delivery > 98%

**User Adoption Success:**
- [ ] 80% of Client Relations users access workflow status via portal (vs logging into Appian directly)
- [ ] 50% of new workflows initiated via portal (vs Appian)
- [ ] Approval response time reduced by 30% (faster notifications)
- [ ] User satisfaction score > 4.0/5.0 in post-launch survey

### Post-MVP Success Criteria (H1 2026)

**Enhanced Features:**
- [ ] Interactive workflow diagram with drag-and-drop
- [ ] In-portal approval workflows (no Appian navigation required)
- [ ] Advanced analytics (trend analysis, bottleneck heatmaps)
- [ ] Document signing integration (DocuSign/Adobe Sign)
- [ ] Mobile app with push notifications (iOS/Android)
- [ ] Bulk workflow initiation (CSV upload)

**Integration Depth:**
- [ ] Appian workflow data combined with Clearwater AUM data in dashboards
- [ ] Auto-population of workflow fields from MS Dynamics (client data)
- [ ] Cross-system reports (e.g., onboarding time vs first-trade time)

---

## Next Steps

### Immediate Actions (Week 1)

1. **Schedule Appian Discovery Call**
   - **Owner:** Wilson TAI
   - **Participants:** HSBC Appian Team, Appian Vendor, Project Team
   - **Objective:** Confirm API availability, webhook support, authentication method
   - **Deliverable:** API access confirmed, documentation obtained, credentials requested

2. **Confirm SSO Configuration**
   - **Owner:** HSBC IT Security
   - **Objective:** Validate SAML SSO between portal and Appian
   - **Deliverable:** SSO configuration details, test environment access

3. **Request Workflow Schema**
   - **Owner:** HSBC Business Analyst
   - **Objective:** Obtain complete workflow field definitions, stage definitions, document requirements
   - **Deliverable:** Appian workflow schema documentation

### Month 1 Actions

4. **Design Webhook Receiver**
   - **Owner:** Technical Lead
   - **Objective:** Design webhook endpoint, authentication, and processing logic
   - **Deliverable:** Technical design document for webhook integration

5. **Design API Client**
   - **Owner:** Technical Lead
   - **Objective:** Design API wrapper for Appian REST API calls
   - **Deliverable:** API client class diagram and error handling logic

6. **Design Portal UI Mockups**
   - **Owner:** UX Designer
   - **Objective:** Create mockups for pipeline dashboard, workflow detail page, approval page
   - **Deliverable:** Figma mockups reviewed and approved by stakeholders

7. **Test API Access**
   - **Owner:** Developer
   - **Objective:** Verify API credentials work, test basic GET/POST operations
   - **Deliverable:** API test script with sample requests/responses

### Month 2 Actions (Development)

8. **Implement Webhook Receiver**
   - **Owner:** Backend Developer
   - **Deliverable:** Webhook endpoint deployed to staging environment

9. **Implement API Client**
   - **Owner:** Backend Developer
   - **Deliverable:** API wrapper class with error handling and retry logic

10. **Implement Portal UI**
    - **Owner:** Frontend Developer
    - **Deliverable:** Pipeline dashboard, workflow detail page, approval page

11. **Implement Real-Time Updates**
    - **Owner:** Full-Stack Developer
    - **Deliverable:** WebSocket integration for dashboard live refresh

### Month 3 Actions (Testing & Launch)

12. **Integration Testing**
    - **Owner:** QA Team
    - **Deliverable:** Test scenarios covering all use cases, end-to-end testing

13. **User Acceptance Testing (UAT)**
    - **Owner:** HSBC Operations Team
    - **Deliverable:** UAT sign-off with no critical issues

14. **Production Deployment**
    - **Owner:** DevOps Team
    - **Deliverable:** Portal deployed to production with Appian integration live

15. **User Training**
    - **Owner:** Training Team
    - **Deliverable:** Training sessions conducted, user guides published

---

## Appendix: Webhook Event Type Definitions

### `workflow.started`
- **Trigger:** New workflow created in Appian
- **Use Case:** Confirmation that workflow initiation succeeded
- **Notification:** "Onboarding workflow initiated for [Mandate Name]"

### `workflow.advanced`
- **Trigger:** Workflow moves from one stage to next
- **Use Case:** Proactive progress updates to Client Relations
- **Notification:** "[Mandate Name] advanced to [Stage Name] (X% complete)"

### `workflow.completed`
- **Trigger:** Final stage completed, mandate activated
- **Use Case:** Celebrate milestone, notify Portfolio Manager
- **Notification:** "🎉 [Mandate Name] is now ACTIVE!"

### `workflow.stalled`
- **Trigger:** Workflow stuck at stage for >48 hours with no activity
- **Use Case:** Alert Operations Manager to investigate bottleneck
- **Notification:** "⚠️ [Mandate Name] stalled at [Stage Name] for [X] days"

### `approval.required`
- **Trigger:** Workflow reaches approval stage
- **Use Case:** Alert approver to take action
- **Notification:** "[Action Required] Approve [Mandate Name]"

### `approval.completed`
- **Trigger:** Approver approves or rejects workflow
- **Use Case:** Confirm approval action taken
- **Notification:** "[Mandate Name] approved by [Approver Name]"

### `document.uploaded`
- **Trigger:** New document attached to workflow
- **Use Case:** Notify Operations Manager of document submission
- **Notification:** "📄 New document uploaded for [Mandate Name]"

### `document.requested`
- **Trigger:** Workflow requires additional document
- **Use Case:** Alert Client Relations to obtain document from client
- **Notification:** "📄 Document requested for [Mandate Name] - [Document Type]"

### `sla.warning`
- **Trigger:** <5 days remaining to SLA deadline
- **Use Case:** Alert Operations Manager of SLA risk
- **Notification:** "🔴 SLA Risk - [Mandate Name] due in [X] days"

### `sla.breached`
- **Trigger:** Workflow exceeds SLA deadline
- **Use Case:** Escalate to management for intervention
- **Notification:** "🔴 SLA BREACHED - [Mandate Name] is overdue"

### `comment.added`
- **Trigger:** User posts comment in workflow
- **Use Case:** Notify mentioned users or workflow participants
- **Notification:** "[User] commented on [Mandate Name]"

### `assignment.changed`
- **Trigger:** Workflow reassigned to different user
- **Use Case:** Notify new assignee to take ownership
- **Notification:** "[Mandate Name] assigned to you by [Assigner]"

---

**END OF DOCUMENT**

**Document Status:** Draft v1.0 - Ready for stakeholder review

**Next Review:** Upon receipt of Appian API access confirmation and schema documentation

**Sign-Off Required From:**
- Wilson C W TAI (Lead Solution Architect)
- HSBC Appian Team Lead
- HSBC Operations Manager (David Wong)
- HSBC Client Relations Manager (Michelle Lee)
