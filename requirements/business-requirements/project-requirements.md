---
# Jira/Confluence Metadata
confluence:
  space: HSBCREQ               # Confluence space key
  parent: Business Requirements   # Parent page title
  labels: [requirement, business]   # Page labels

jira:
  project: HSBC                 # Jira project key
  issue_type: Story             # Issue type
  components: [Requirements]    # Components
  labels: [requirement, business]   # Issue labels
  custom_fields:
    deliverable: "D1.0"         # Deliverable reference
    work_package: "WP1"         # Work package reference

# Document Metadata
title: "Requirement: [Requirement Name]"
status: draft                   # draft, in-review, approved, implemented
version: 1.0
author: [Your Name]
created: 2025-10-07
last_updated: 2025-10-07
reviewers: []                   # List of reviewer names
related_docs:
  - requirements/business-requirements/[related-req]
  - specifications/features/[related-feature]
---

# Requirement: [Requirement Name]

## Executive Summary

<!-- 2-3 sentence summary of this requirement -->

[Brief description of what this requirement is about and why it matters to the business.]

**Priority:** High / Medium / Low
**Status:** Draft
**Target Delivery:** [Quarter/Date]

---

## Problem Statement

### Current Situation

<!-- Describe the current state and the problems it creates -->

[Detailed description of the current situation, pain points, and inefficiencies. Include specific examples and quantifiable impacts where possible.]

**Key Pain Points:**
- Pain point 1 - [Impact]
- Pain point 2 - [Impact]
- Pain point 3 - [Impact]

### Desired Outcome

<!-- What does success look like? -->

[Description of the ideal future state once this requirement is fulfilled.]

**Expected Benefits:**
- Benefit 1 - [Quantifiable impact]
- Benefit 2 - [Quantifiable impact]
- Benefit 3 - [Quantifiable impact]

### Business Impact

<!-- Why is this important? What happens if we don't do this? -->

**If we solve this:**
- Positive impact 1
- Positive impact 2
- Positive impact 3

**If we don't solve this:**
- Negative consequence 1
- Negative consequence 2
- Negative consequence 3

---

## Stakeholders

### Primary Stakeholders

<!-- Who are the key people affected by or involved in this requirement? -->

| Stakeholder | Role | Interest | Influence |
|-------------|------|----------|-----------|
| [Name/Group] | [Role/Department] | [What they care about] | High/Med/Low |
| [Name/Group] | [Role/Department] | [What they care about] | High/Med/Low |

### End Users

<!-- Who will actually use this? -->

**User Group 1:** [Description]
- **Size:** [Number of users]
- **Frequency of Use:** [Daily / Weekly / Monthly]
- **Technical Proficiency:** [Low / Medium / High]

**User Group 2:** [Description]
- **Size:** [Number of users]
- **Frequency of Use:** [Daily / Weekly / Monthly]
- **Technical Proficiency:** [Low / Medium / High]

---

## User Personas

### Persona 1: [Name/Role]

**Background:**
- **Demographics:** [Age range, job level, department]
- **Experience:** [Years in role, technical background]
- **Goals:** [What they're trying to achieve]

**Needs:**
- Need 1 - [Description]
- Need 2 - [Description]
- Need 3 - [Description]

**Pain Points:**
- Pain point 1 - [Description]
- Pain point 2 - [Description]

**Quote:** "[A representative quote from this persona]"

### Persona 2: [Name/Role]

**Background:**
- **Demographics:** [Age range, job level, department]
- **Experience:** [Years in role, technical background]
- **Goals:** [What they're trying to achieve]

**Needs:**
- Need 1 - [Description]
- Need 2 - [Description]
- Need 3 - [Description]

**Pain Points:**
- Pain point 1 - [Description]
- Pain point 2 - [Description]

**Quote:** "[A representative quote from this persona]"

---

## Use Cases

### Use Case 1: [Name]

**Actor:** [User role]
**Goal:** [What the user wants to accomplish]
**Frequency:** [How often this happens]

**Preconditions:**
- Condition 1
- Condition 2

**Main Flow:**
1. User does [action]
2. System responds with [response]
3. User does [action]
4. System responds with [response]
5. Result: [Outcome]

**Alternative Flows:**
- **Alt 1:** [Description of alternative scenario]
- **Alt 2:** [Description of alternative scenario]

**Exception Flows:**
- **Error 1:** [Description of error scenario and handling]
- **Error 2:** [Description of error scenario and handling]

**Postconditions:**
- Condition 1
- Condition 2

### Use Case 2: [Name]

<!-- Repeat for each major use case -->

---

## Functional Requirements

<!-- Specific, testable requirements for what the system must do -->

### Core Functionality

**REQ-F-001:** [Requirement Description]
- **Priority:** Must Have / Should Have / Nice to Have
- **Rationale:** [Why this is needed]
- **Acceptance Criteria:**
  - [ ] Criterion 1
  - [ ] Criterion 2
  - [ ] Criterion 3

**REQ-F-002:** [Requirement Description]
- **Priority:** Must Have / Should Have / Nice to Have
- **Rationale:** [Why this is needed]
- **Acceptance Criteria:**
  - [ ] Criterion 1
  - [ ] Criterion 2
  - [ ] Criterion 3

**REQ-F-003:** [Requirement Description]
- **Priority:** Must Have / Should Have / Nice to Have
- **Rationale:** [Why this is needed]
- **Acceptance Criteria:**
  - [ ] Criterion 1
  - [ ] Criterion 2
  - [ ] Criterion 3

### Data Requirements

**REQ-D-001:** [Data Requirement]
- **Description:** [What data is needed]
- **Source:** [Where data comes from]
- **Format:** [Data format/structure]
- **Quality:** [Data quality requirements]

**REQ-D-002:** [Data Requirement]
- **Description:** [What data is needed]
- **Source:** [Where data comes from]
- **Format:** [Data format/structure]
- **Quality:** [Data quality requirements]

### Integration Requirements

**REQ-I-001:** [Integration Requirement]
- **System:** [External system name]
- **Purpose:** [Why integration is needed]
- **Method:** [API / File Transfer / Database / etc.]
- **Frequency:** [Real-time / Batch / On-demand]

**REQ-I-002:** [Integration Requirement]
- **System:** [External system name]
- **Purpose:** [Why integration is needed]
- **Method:** [API / File Transfer / Database / etc.]
- **Frequency:** [Real-time / Batch / On-demand]

---

## Non-Functional Requirements

### Performance

**REQ-P-001:** Response Time
- Maximum response time: [X] seconds for [Y]% of requests
- Rationale: [Why this performance level is needed]

**REQ-P-002:** Throughput
- Handle [X] concurrent users
- Process [Y] transactions per minute
- Rationale: [Why this throughput is needed]

### Usability

**REQ-U-001:** User Experience
- Maximum [X] clicks to complete primary task
- Mobile-responsive design required
- Rationale: [Why this matters]

**REQ-U-002:** Accessibility
- WCAG 2.1 Level AA compliance
- Support for screen readers
- Rationale: [Why this matters]

### Security

**REQ-S-001:** Authentication
- SSO integration required
- Multi-factor authentication for sensitive operations
- Rationale: [Why this security level is needed]

**REQ-S-002:** Authorization
- Role-based access control
- Audit logging for all data access
- Rationale: [Why this security level is needed]

**REQ-S-003:** Data Protection
- Encryption in transit (TLS 1.2+)
- Encryption at rest for sensitive data
- Rationale: [Why this security level is needed]

### Compliance

**REQ-C-001:** Regulatory Compliance
- Compliant with: [GDPR / HKMA / etc.]
- Data retention: [Requirements]
- Rationale: [Why this compliance is needed]

### Reliability

**REQ-R-001:** Availability
- 99.9% uptime SLA
- Planned maintenance windows: [Schedule]
- Rationale: [Why this availability is needed]

**REQ-R-002:** Disaster Recovery
- RPO: [Recovery Point Objective]
- RTO: [Recovery Time Objective]
- Rationale: [Why these metrics are needed]

---

## Success Metrics

<!-- How will we measure if this requirement delivers value? -->

### Key Performance Indicators (KPIs)

**KPI 1:** [Metric Name]
- **Current:** [Baseline value]
- **Target:** [Target value]
- **Timeline:** [When to achieve]
- **Measurement Method:** [How to measure]

**KPI 2:** [Metric Name]
- **Current:** [Baseline value]
- **Target:** [Target value]
- **Timeline:** [When to achieve]
- **Measurement Method:** [How to measure]

**KPI 3:** [Metric Name]
- **Current:** [Baseline value]
- **Target:** [Target value]
- **Timeline:** [When to achieve]
- **Measurement Method:** [How to measure]

### Success Criteria

<!-- What conditions must be met to consider this requirement successfully implemented? -->

- [ ] All "Must Have" functional requirements implemented
- [ ] All acceptance criteria met
- [ ] User acceptance testing passed
- [ ] Performance targets achieved
- [ ] Security requirements satisfied
- [ ] KPI targets on track

---

## Constraints and Assumptions

### Constraints

<!-- What limitations or restrictions must we work within? -->

**Technical Constraints:**
- Constraint 1 - [Description and impact]
- Constraint 2 - [Description and impact]

**Business Constraints:**
- Constraint 1 - [Description and impact]
- Constraint 2 - [Description and impact]

**Budget Constraints:**
- Maximum budget: [Amount]
- Timeline: Must deliver by [Date]

**Regulatory Constraints:**
- Compliance requirement 1
- Compliance requirement 2

### Assumptions

<!-- What are we assuming to be true? These should be validated. -->

1. **Assumption:** [Description]
   - **Impact if incorrect:** [What happens if this assumption is wrong]
   - **Validation method:** [How to validate this assumption]

2. **Assumption:** [Description]
   - **Impact if incorrect:** [What happens if this assumption is wrong]
   - **Validation method:** [How to validate this assumption]

### Dependencies

<!-- What must be in place or completed before this requirement can be fulfilled? -->

- **Dependency 1:** [Description]
  - Status: [Not Started / In Progress / Complete]
  - Owner: [Team/Person]

- **Dependency 2:** [Description]
  - Status: [Not Started / In Progress / Complete]
  - Owner: [Team/Person]

---

## Risks and Mitigation

<!-- What could go wrong and how will we handle it? -->

| Risk | Probability | Impact | Mitigation Strategy | Owner |
|------|------------|--------|---------------------|-------|
| [Risk description] | High/Med/Low | High/Med/Low | [How to mitigate] | [Name] |
| [Risk description] | High/Med/Low | High/Med/Low | [How to mitigate] | [Name] |
| [Risk description] | High/Med/Low | High/Med/Low | [How to mitigate] | [Name] |

---

## Out of Scope

<!-- What is explicitly NOT included in this requirement? -->

- Item 1 - [Why it's out of scope]
- Item 2 - [Why it's out of scope]
- Item 3 - [Why it's out of scope]

---

## Open Questions

<!-- Questions that need to be answered -->

1. **Question:** [Description]
   - **Decision Needed By:** [Date]
   - **Owner:** [Name]
   - **Status:** Open / Resolved

2. **Question:** [Description]
   - **Decision Needed By:** [Date]
   - **Owner:** [Name]
   - **Status:** Open / Resolved

---

## Approval and Sign-off

<!-- Track approvals -->

| Role | Name | Status | Date | Comments |
|------|------|--------|------|----------|
| Business Owner | [Name] | Pending / Approved | YYYY-MM-DD | [Comments] |
| Product Manager | [Name] | Pending / Approved | YYYY-MM-DD | [Comments] |
| Technical Lead | [Name] | Pending / Approved | YYYY-MM-DD | [Comments] |

---

## References

<!-- Related documents and external resources -->

- [Link to business case document]
- [Link to market research]
- [Link to competitor analysis]
- [Link to user research findings]

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-07 | [Name] | Initial draft |

---

## Appendix

### User Research Data

[Summary of user interviews, surveys, or research findings]

### Competitive Analysis

[Summary of how competitors solve this problem]

### Cost-Benefit Analysis

[Financial analysis if relevant]
