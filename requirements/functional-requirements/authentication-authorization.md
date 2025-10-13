---
# Jira/Confluence Metadata
confluence:
  space: HSBCREQ
  parent: Functional Requirements
  labels: [requirement, functional, security, authentication]

jira:
  project: HSBC
  issue_type: Story
  components: [Requirements, Security]
  labels: [requirement, security, authentication]
  custom_fields:
    deliverable: "D1.0"
    work_package: "WP1"

# Document Metadata
title: "Requirement: Authentication and Authorization System"
status: approved
version: 2.0
author: Security Team
created: 2025-09-10
last_updated: 2025-10-07
reviewers: [Security Officer, Compliance Officer, Technical Lead, Product Manager]
related_docs:
  - specifications/features/sso-authentication-rbac
  - specifications/architecture/adrs/adr-003-authentication-strategy
---

# Requirement: Authentication and Authorization System

## Executive Summary

The HSBC Client Portal requires a robust authentication and authorization system that integrates with existing HSBC identity infrastructure (OpenAM, Entra ID) to ensure secure access control for all users. The system must support SSO, role-based access control, session management, and comprehensive audit logging to meet HSBC security standards and regulatory requirements.

**Priority:** Critical
**Status:** Approved
**Target Delivery:** Q4 2025 (MVP)

---

## Problem Statement

### Current Situation

HSBC Asset Management teams currently access multiple disconnected systems, each with its own authentication mechanism:
- Different login credentials for different systems
- No centralized access control
- Inconsistent session management
- Limited audit trails
- Manual user provisioning and de-provisioning
- No integration with HSBC's enterprise identity systems

**Key Pain Points:**
- **Security Risks:** Inconsistent authentication mechanisms increase vulnerability to unauthorized access
- **User Frustration:** Multiple logins create friction and password fatigue
- **Audit Challenges:** Cannot easily track who accessed what across systems
- **Compliance Gaps:** Difficulty demonstrating access controls during regulatory reviews
- **Operational Overhead:** Manual user management across systems is time-consuming and error-prone

### Desired Outcome

A unified authentication and authorization system that:

**Single Sign-On:**
- Users authenticate once with HSBC credentials
- Seamless access to all portal features
- Automatic session management

**Role-Based Access Control:**
- Granular permissions based on user roles
- Client/mandate-level data segregation
- Centralized permission management

**Enterprise Integration:**
- Integration with HSBC OpenAM for authentication
- Integration with Entra ID for role/group information
- Automated user provisioning and de-provisioning

**Security and Compliance:**
- Complete audit trail of all authentication events
- Session timeout and security controls
- Compliance with HSBC security standards
- Meet HKMA regulatory requirements

**Expected Benefits:**
- **Security:** Reduced risk through centralized, enterprise-grade authentication
- **User Experience:** One-click access to portal via SSO
- **Compliance:** Complete audit trail for regulatory reviews
- **Efficiency:** Automated user management reduces admin overhead
- **Visibility:** Real-time visibility into user access patterns

### Business Impact

**If we solve this:**
- Eliminate security vulnerabilities from fragmented authentication
- Reduce login time from 2-3 minutes to < 5 seconds
- Pass security audits with complete access logs
- Automate user provisioning (save 2 hours per user)
- Enable secure client self-service

**If we don't solve this:**
- Security incidents from weak authentication
- Regulatory penalties for inadequate access controls
- User frustration and low adoption
- Operational risk from manual access management
- Cannot meet HKMA requirements

---

## Stakeholders

### Primary Stakeholders

| Stakeholder | Role | Interest | Influence |
|-------------|------|----------|-----------|
| Security Officer | Security Lead | Ensure enterprise security standards | High |
| Compliance Officer | Regulatory Compliance | Meet HKMA and audit requirements | High |
| IT Director | Technology Owner | Integration with HSBC systems | High |
| All Portal Users | End Users | Easy, secure access | Medium |
| System Administrators | Operations | User and permission management | Medium |

### End Users

**User Group 1: Internal Users (Primary)**
- **Size:** 125 users
- **Frequency of Use:** Daily, 4-8 hours per day
- **Technical Proficiency:** Medium
- **Key Needs:** Fast SSO login, appropriate access to client data

**User Group 2: System Administrators**
- **Size:** 5 users
- **Frequency of Use:** Daily, ad-hoc for user management
- **Technical Proficiency:** High
- **Key Needs:** User provisioning, role assignment, access audit

**User Group 3: External Auditors (Future)**
- **Size:** Variable (2-10 during audits)
- **Frequency of Use:** Periodic (during audits)
- **Technical Proficiency:** Medium
- **Key Needs:** Read-only access to audit logs

---

## User Personas

### Persona 1: Sarah Chen - Senior Portfolio Director

**Background:**
- **Demographics:** 42 years old, 15 years with HSBC
- **Experience:** Power user of multiple HSBC systems
- **Goals:** Quick access to client data, minimal authentication friction

**Needs:**
- One-click SSO login with HSBC credentials
- Stay logged in during work day (8 hours)
- No repeated authentication prompts
- Access to all clients under her management

**Pain Points:**
- Current systems require multiple logins
- Password fatigue from different credentials
- Authentication delays interrupt workflow
- Sometimes locked out after multiple failed attempts

**Quote:** "I need to log in once in the morning and get to work. Constantly entering passwords kills my productivity."

### Persona 2: James Liu - Security Administrator

**Background:**
- **Demographics:** 35 years old, 6 years with HSBC IT
- **Experience:** Manages identity and access across systems
- **Goals:** Secure access control, efficient user management, audit compliance

**Needs:**
- Centralized user provisioning and de-provisioning
- Role-based permission assignment
- Access to complete audit logs
- Alerts for suspicious authentication patterns

**Pain Points:**
- Manual user setup across multiple systems
- Difficult to track access across fragmented systems
- Time-consuming to revoke access when users leave
- Limited visibility into authentication failures

**Quote:** "I need automated provisioning integrated with HR systems and complete visibility into who's accessing what."

### Persona 3: Rachel Wong - Compliance Officer

**Background:**
- **Demographics:** 40 years old, 10 years in compliance
- **Experience:** Manages regulatory compliance and audits
- **Goals:** Demonstrate access controls, pass audits, meet HKMA requirements

**Needs:**
- Complete audit trail of authentication events
- Reports on access patterns
- Evidence of proper access controls
- Quick response to audit requests

**Pain Points:**
- Scattered logs across systems
- Difficult to demonstrate access controls
- Manual compilation of audit evidence
- Uncertainty about data access compliance

**Quote:** "During audits, I need to show auditors that we have proper access controls. With fragmented systems, that's nearly impossible."

---

## Use Cases

### Use Case 1: Daily SSO Login

**Actor:** Portfolio Director (Sarah)
**Goal:** Access portal at start of workday
**Frequency:** Daily (once per day)

**Preconditions:**
- User has valid HSBC credentials
- User's account is active
- OpenAM is operational

**Main Flow:**
1. User navigates to portal URL in browser
2. Portal detects no active session
3. User redirected to HSBC OpenAM login page
4. User enters HSBC credentials (if not already authenticated)
5. OpenAM validates credentials
6. OpenAM redirects back to portal with authentication token
7. Portal exchanges token for JWT
8. Portal loads user profile and permissions
9. User lands on dashboard
10. Session active for 8 hours

**Alternative Flows:**
- **Alt 1 (Already Authenticated to OpenAM):** Skip steps 4-5, immediate redirect
- **Alt 2 (Multi-Factor Required):** OpenAM prompts for MFA before step 5
- **Alt 3 (Mobile Device):** Same flow, mobile-optimized UI

**Exception Flows:**
- **Error 1 (Invalid Credentials):** OpenAM shows error, user can retry
- **Error 2 (Account Locked):** OpenAM shows locked message, user contacts IT
- **Error 3 (OpenAM Unavailable):** Portal shows service unavailable message
- **Error 4 (User Not Authorized):** Portal shows "not authorized" message, logs attempt

**Postconditions:**
- User authenticated and session active
- Login event logged in audit system
- User can access portal features based on role

### Use Case 2: Access Client Data with Permission Check

**Actor:** Client Servicing Representative
**Goal:** View client mandate details
**Frequency:** 20-30 times per day

**Preconditions:**
- User is authenticated
- User has viewer role or higher
- Client mandate exists

**Main Flow:**
1. User searches for client by name
2. User clicks on client from search results
3. Portal checks user's client access permissions
4. Portal verifies user has access to this client
5. Portal loads client dashboard
6. User views mandate details
7. Access logged in audit system

**Alternative Flows:**
- **Alt 1 (Multiple Mandates):** User sees list of mandates, selects specific one
- **Alt 2 (Recent Access):** Client appears in user's recent list

**Exception Flows:**
- **Error 1 (No Permission):** Portal shows "Access Denied" message, logs denial
- **Error 2 (Client Not Found):** Portal shows "Not Found" message
- **Error 3 (Session Expired):** Portal redirects to login, preserves intended destination

**Postconditions:**
- If authorized: User views client data, access logged
- If not authorized: Access denied, denial logged

### Use Case 3: Administrator Provisions New User

**Actor:** System Administrator (James)
**Goal:** Grant portal access to new employee
**Frequency:** 2-3 times per week

**Preconditions:**
- New employee onboarded in HR system
- Employee has HSBC AD account
- Administrator has admin role

**Main Flow:**
1. New employee record synced from Entra ID
2. Administrator logs into portal admin section
3. Administrator searches for new employee
4. Administrator selects employee from list
5. Administrator assigns role (viewer, operations, etc.)
6. Administrator assigns client access
7. Administrator saves configuration
8. System creates user record
9. System sends welcome email to employee
10. User provisioning logged

**Alternative Flows:**
- **Alt 1 (Bulk Import):** Administrator uploads CSV of multiple users
- **Alt 2 (Template Role):** Administrator applies role template for common setups

**Exception Flows:**
- **Error 1 (User Already Exists):** System shows error, allows update instead
- **Error 2 (Invalid Role):** System validates and shows error
- **Error 3 (No Client Access):** Administrator must assign at least one client

**Postconditions:**
- User account active and configured
- User can log in on next attempt
- Welcome email sent
- Provisioning logged in audit trail

### Use Case 4: Session Timeout and Re-authentication

**Actor:** Any authenticated user
**Goal:** Handle session expiration gracefully
**Frequency:** Once per 8-hour session (idle timeout at 30 minutes)

**Preconditions:**
- User authenticated and active session
- User inactive for 30 minutes (idle timeout)

**Main Flow:**
1. System monitors user activity
2. At 25 minutes idle, system shows warning modal
3. User can click "Stay Logged In" to refresh session
4. If user clicks, session refreshed, continue work
5. Warning dismissed

**Alternative Flows:**
- **Alt 1 (User Continues Working):** Activity detected, timer resets automatically
- **Alt 2 (Absolute Timeout):** After 8 hours, force re-authentication regardless

**Exception Flows:**
- **Error 1 (No Response to Warning):** At 30 minutes, session terminated
- **Error 2 (During Form Submission):** System saves form state, prompts re-auth, restores state

**Postconditions:**
- If renewed: Session extended, user continues work
- If expired: User logged out, redirected to login, state preserved

---

## Functional Requirements

### Core Functionality

**REQ-F-001: SSO Integration with HSBC OpenAM**
- **Priority:** Must Have
- **Rationale:** Security requirement, enterprise standard
- **Acceptance Criteria:**
  - [ ] Portal redirects to HSBC OpenAM for authentication
  - [ ] Portal accepts and validates AMToken from OpenAM
  - [ ] Portal exchanges AMToken for internal JWT
  - [ ] SSO works across browser tabs/windows
  - [ ] Login completes in < 5 seconds (p95)

**REQ-F-002: JWT Token Management**
- **Priority:** Must Have
- **Rationale:** Secure, stateless authentication
- **Acceptance Criteria:**
  - [ ] JWT issued with 30-minute expiration
  - [ ] JWT contains user ID, role, permissions
  - [ ] JWT signed with RS256 (asymmetric)
  - [ ] JWT stored in httpOnly, secure cookie
  - [ ] Automatic token refresh before expiration

**REQ-F-003: Role-Based Access Control**
- **Priority:** Must Have
- **Rationale:** Data security and compliance
- **Acceptance Criteria:**
  - [ ] Four roles supported: Viewer, Approver, Operations, Admin
  - [ ] Roles map to specific permissions
  - [ ] Permission checks at API and UI layers
  - [ ] Permission denied shows appropriate error message
  - [ ] Role assignment only by administrators

**REQ-F-004: Client-Level Access Control**
- **Priority:** Must Have
- **Rationale:** Data segregation requirement
- **Acceptance Criteria:**
  - [ ] Users assigned to specific clients/mandates
  - [ ] Users only see data for assigned clients
  - [ ] Attempt to access unauthorized client denied
  - [ ] Access denials logged
  - [ ] Client access managed by administrators

**REQ-F-005: Session Management**
- **Priority:** Must Have
- **Rationale:** Security and user experience
- **Acceptance Criteria:**
  - [ ] Session timeout after 30 minutes idle
  - [ ] Session timeout warning at 25 minutes
  - [ ] Absolute session timeout at 8 hours
  - [ ] Concurrent session limit: 3 per user
  - [ ] Logout invalidates session immediately

**REQ-F-006: Entra ID Integration**
- **Priority:** Must Have
- **Rationale:** Automated user provisioning
- **Acceptance Criteria:**
  - [ ] User roles synced from Entra ID groups
  - [ ] New users auto-created from Entra ID
  - [ ] Departed users auto-disabled
  - [ ] Role changes synced daily
  - [ ] Sync failures reported to administrators

**REQ-F-007: User Management Interface**
- **Priority:** Must Have
- **Rationale:** Administrator operational needs
- **Acceptance Criteria:**
  - [ ] Admin can view all users
  - [ ] Admin can assign/change user roles
  - [ ] Admin can assign client access
  - [ ] Admin can enable/disable users
  - [ ] All changes logged in audit trail

**REQ-F-008: Audit Logging**
- **Priority:** Must Have
- **Rationale:** Compliance and security
- **Acceptance Criteria:**
  - [ ] All login attempts logged (success and failure)
  - [ ] All logout events logged
  - [ ] All permission denials logged
  - [ ] All role/permission changes logged
  - [ ] Logs include user ID, IP, timestamp, action
  - [ ] Logs immutable and retained 7 years

### Data Requirements

**REQ-D-001: User Profile Data**
- **Description:** Core user information
- **Source:** HSBC OpenAM and Entra ID
- **Format:** JSON via REST API
- **Quality:** 100% accuracy, real-time sync on authentication

**REQ-D-002: Role and Permission Data**
- **Description:** Role definitions and permission mappings
- **Source:** Portal configuration, Entra ID groups
- **Format:** Database records
- **Quality:** Validated on update, versioned changes

**REQ-D-003: Client Access Assignments**
- **Description:** User-to-client access mappings
- **Source:** Administrator assignment
- **Format:** Database join tables
- **Quality:** Referential integrity enforced

### Integration Requirements

**REQ-I-001: HSBC OpenAM Integration**
- **System:** HSBC DSP Staff OpenAM
- **Purpose:** Primary authentication
- **Method:** OAuth 2.0 / SAML-like flow via web redirect
- **Frequency:** Every login (real-time)

**REQ-I-002: Entra ID Integration**
- **System:** Microsoft Entra ID (Azure AD)
- **Purpose:** User provisioning and role sync
- **Method:** Microsoft Graph API
- **Frequency:** Daily batch sync + real-time on authentication

**REQ-I-003: HSBC Identity Bridge**
- **System:** HSBC Identity Bridge
- **Purpose:** Federated identity management
- **Method:** REST API
- **Frequency:** Real-time during authentication

---

## Non-Functional Requirements

### Performance

**REQ-P-001: Authentication Response Time**
- Maximum time from click to dashboard: 5 seconds (p95)
- Rationale: User experience and productivity

**REQ-P-002: Permission Check Performance**
- Maximum time for permission check: 100ms (p95)
- Rationale: Frequent operation, must not impact UX

**REQ-P-003: Concurrent Authentication**
- Support 50 simultaneous login requests
- Rationale: Morning peak (8-9 AM HKT)

### Usability

**REQ-U-001: Single Sign-On**
- One-click login if already authenticated to OpenAM
- No additional username/password entry required
- Rationale: Minimize authentication friction

**REQ-U-002: Clear Error Messages**
- User-friendly error messages for all auth failures
- Guidance on how to resolve common issues
- Rationale: Reduce support burden

**REQ-U-003: Session Timeout Warning**
- Warning 5 minutes before timeout
- One-click session renewal
- Rationale: Prevent data loss from unexpected logout

### Security

**REQ-S-001: Token Security**
- JWT in httpOnly, secure, SameSite=Strict cookie
- No tokens in localStorage or sessionStorage
- Rationale: Prevent XSS token theft

**REQ-S-002: Password Policy**
- Portal does not handle passwords (delegated to OpenAM)
- OpenAM enforces HSBC password policy
- Rationale: Centralized password management

**REQ-S-003: Session Security**
- Session binding to IP address (optional strict mode)
- Session fixation prevention
- CSRF protection on all state-changing operations
- Rationale: Prevent session hijacking

**REQ-S-004: Rate Limiting**
- Maximum 5 login attempts per minute per user
- Account lockout after 5 failed attempts
- Rationale: Prevent brute force attacks

### Compliance

**REQ-C-001: HKMA Compliance**
- Authentication meets HKMA requirements for financial services
- Multi-factor authentication support (via OpenAM)
- Rationale: Regulatory requirement

**REQ-C-002: Audit Trail**
- Complete audit trail of all authentication events
- Logs immutable and tamper-proof
- 7-year retention period
- Rationale: HKMA and internal audit requirements

**REQ-C-003: Data Residency**
- User authentication data stored in Hong Kong
- No cross-border data transfer without approval
- Rationale: Data privacy regulations

### Reliability

**REQ-R-001: Authentication Availability**
- 99.9% availability SLA
- Graceful degradation if OpenAM unavailable
- Rationale: Critical system, minimal downtime

**REQ-R-002: Disaster Recovery**
- RPO: 1 hour (maximum data loss)
- RTO: 4 hours (maximum recovery time)
- Rationale: Business continuity

---

## Success Metrics

### Key Performance Indicators (KPIs)

**KPI 1: Authentication Success Rate**
- **Current:** N/A (new system)
- **Target:** > 99.5% (excluding invalid credentials)
- **Timeline:** From go-live
- **Measurement Method:** Success rate = successful logins / total attempts

**KPI 2: Login Time**
- **Current:** 2-3 minutes (multiple systems)
- **Target:** < 5 seconds (p95)
- **Timeline:** From go-live
- **Measurement Method:** Time from click to dashboard display

**KPI 3: Security Incidents**
- **Current:** Unknown (no tracking)
- **Target:** Zero unauthorized access incidents
- **Timeline:** Ongoing
- **Measurement Method:** Security incident reports

**KPI 4: User Satisfaction**
- **Current:** Unknown
- **Target:** > 85% satisfaction with authentication
- **Timeline:** 3 months post-launch
- **Measurement Method:** User survey

**KPI 5: Administrative Efficiency**
- **Current:** 2 hours per user provisioning
- **Target:** 15 minutes per user (automated)
- **Timeline:** From go-live
- **Measurement Method:** Time tracking

### Success Criteria

- [ ] 99.5% authentication success rate (excluding invalid credentials)
- [ ] < 5 seconds login time (p95)
- [ ] Zero security incidents in first 6 months
- [ ] 85% user satisfaction
- [ ] 100% audit coverage of authentication events
- [ ] Automated user provisioning operational

---

## Constraints and Assumptions

### Constraints

**Technical Constraints:**
- Must integrate with existing HSBC OpenAM (cannot replace)
- Must use HSBC standard JWT format
- Cannot modify Entra ID schema
- Must run on approved GCP services

**Business Constraints:**
- Budget: $80K for authentication system (part of $500K total)
- Timeline: Must launch with portal MVP (Q4 2025)
- No disruption to existing OpenAM users

**Regulatory Constraints:**
- HKMA compliance mandatory
- 7-year audit trail retention
- Multi-factor authentication required for admin functions
- Data residency in Hong Kong

### Assumptions

1. **Assumption:** HSBC OpenAM will be available 99.9% of the time
   - **Impact if incorrect:** Portal unavailable, no user access
   - **Validation method:** Review OpenAM SLA with HSBC IT

2. **Assumption:** Entra ID sync can happen daily
   - **Impact if incorrect:** User access delays, manual provisioning needed
   - **Validation method:** Confirm with HSBC AD team

3. **Assumption:** All users have HSBC AD accounts
   - **Impact if incorrect:** Cannot provision some users
   - **Validation method:** HR verification

4. **Assumption:** JWT tokens are acceptable to all consuming services
   - **Impact if incorrect:** Integration issues with other systems
   - **Validation method:** Architecture review

5. **Assumption:** 30-minute session timeout is acceptable to users
   - **Impact if incorrect:** User frustration, productivity impact
   - **Validation method:** User acceptance testing

### Dependencies

- **Dependency 1:** HSBC OpenAM API access and documentation
  - Status: Approved, documentation received
  - Owner: HSBC IT Security Team

- **Dependency 2:** Entra ID service account and API access
  - Status: In Progress (application pending)
  - Owner: HSBC Identity Team

- **Dependency 3:** GCP Secret Manager for key storage
  - Status: Complete
  - Owner: Prive Infrastructure Team

- **Dependency 4:** Kong API Gateway for token validation
  - Status: Complete
  - Owner: Prive API Team

---

## Risks and Mitigation

| Risk | Probability | Impact | Mitigation Strategy | Owner |
|------|------------|--------|---------------------|-------|
| OpenAM integration delays | Medium | High | Early integration testing, mock OpenAM for development | Technical Lead |
| Entra ID sync failures | Medium | Medium | Daily reconciliation job, manual override capability | DevOps Lead |
| JWT security vulnerabilities | Low | High | Security review, penetration testing, key rotation | Security Officer |
| Session hijacking attacks | Low | High | IP binding, CSRF protection, security monitoring | Security Officer |
| User adoption resistance to SSO | Low | Medium | Training, clear documentation, support channels | Product Manager |
| Performance issues at scale | Medium | Medium | Load testing, caching, horizontal scaling | Technical Lead |
| Compliance audit failure | Low | High | Pre-audit with internal compliance, comprehensive logging | Compliance Officer |

---

## Out of Scope

- **Multi-tenant SSO** - Single HSBC tenant only
- **Social login** - No Google/Facebook login
- **Passwordless authentication** - Not in MVP (future consideration)
- **Biometric authentication** - Hardware requirement, out of scope
- **Custom authentication UI** - Use OpenAM standard UI
- **Real-time session management dashboard** - Admin UI minimal in MVP
- **Advanced threat detection** - Basic rate limiting only in MVP

---

## Open Questions

1. **Question:** Should we implement IP whitelisting for admin users?
   - **Decision Needed By:** 2025-10-15
   - **Owner:** Security Officer
   - **Status:** Under evaluation

2. **Question:** What is the acceptable session timeout for mobile users?
   - **Decision Needed By:** 2025-10-20
   - **Owner:** Product Manager
   - **Status:** Pending user research

---

## Approval and Sign-off

| Role | Name | Status | Date | Comments |
|------|------|--------|------|----------|
| Security Officer | James Liu | Approved | 2025-09-20 | Security requirements meet HSBC standards |
| Compliance Officer | Rachel Wong | Approved | 2025-09-18 | Audit requirements satisfied |
| IT Director | Michael Chen | Approved | 2025-09-20 | Integration approach approved |
| Technical Lead | David Kim | Approved | 2025-09-19 | Technical feasibility confirmed |
| Product Manager | Lisa Tan | Approved | 2025-09-20 | Requirements align with product vision |

---

## References

- [HSBC Security Standards v2.1](internal-link)
- [HKMA Authentication Guidelines](external-link)
- [OpenAM Integration Guide](internal-link)
- [Entra ID API Documentation](https://docs.microsoft.com/graph)
- [OAuth 2.0 Best Practices](https://tools.ietf.org/html/rfc8252)

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-09-10 | Security Team | Initial draft |
| 1.5 | 2025-09-15 | Security Team | Added Entra ID integration requirements |
| 2.0 | 2025-10-07 | Security Team | Final version with all stakeholder approvals |
