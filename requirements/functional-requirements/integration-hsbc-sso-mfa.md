---
# Document Metadata
title: "Functional Requirement: HSBC SSO/MFA Integration"
status: draft
version: 1.0
author: Project Team
created: 2025-10-23
last_updated: 2025-10-23
reviewers:
  - Wilson C W TAI (Lead Solution Architect)
  - Jason Morrissey (Initiative Lead)
  - HSBC IT Security Team
  - HSBC Identity & Access Management Team
related_docs:
  - requirements/business-requirements/client-portal-mvp.md
  - requirements/business-requirements/user-personas-am.md
  - requirements/business-requirements/GAP-ANALYSIS.md
  - requirements/functional-requirements/integration-clearwater.md
  - requirements/functional-requirements/integration-appian.md
  - requirements/functional-requirements/integration-seismic.md
  - requirements/functional-requirements/integration-qlik-sense.md
  - requirements/functional-requirements/integration-msdynamics.md

# Integration Metadata
integration:
  system_name: "HSBC SSO/MFA"
  vendor: "HSBC Internal (Identity & Access Management)"
  purpose: "Authentication, authorization, identity federation"
  criticality: "Critical - MVP Mandatory"
  integration_type: "SAML 2.0 SSO + HSBC MFA"
  data_flow: "Bidirectional (Authentication assertions)"
  mvp_priority: "Critical - Week 1"
---

# Functional Requirement: HSBC SSO/MFA Integration

## Executive Summary

### Purpose
This document defines the functional requirements for integrating HSBC's Single Sign-On (SSO) and Multi-Factor Authentication (MFA) systems with the HSBC Asset Management Client Portal. SSO/MFA integration is **critical for MVP** as it provides secure authentication for all portal users (internal staff and external clients) while ensuring compliance with HSBC security policies.

### Integration Overview

**System:** HSBC Enterprise SSO/MFA (Identity & Access Management)
**Primary Function:** User authentication, multi-factor authentication, session management, role-based access control (RBAC)
**Integration Type:** SAML 2.0 SSO + HSBC MFA
**MVP Criticality:** Critical - Mandatory for MVP security and compliance
**Expected MVP Delivery:** Week 1-2 (foundation for all other integrations)

**Key Capabilities Required:**
- Single Sign-On (SSO) for internal staff (HSBC employees)
- Single Sign-On (SSO) for external clients (institutional investors)
- Multi-Factor Authentication (MFA) for all users
- Role-Based Access Control (RBAC) - user roles and permissions
- Session management (timeout, concurrent sessions, logout)
- Identity federation with downstream systems (Qlik, Appian, Clearwater APIs)

### Integration Architecture

**Recommended Approach:** SAML 2.0 SSO with HSBC Identity Provider (IdP)

**Architecture:**
```
┌─────────────────┐                              ┌─────────────────┐
│                 │   1. User navigates to       │                 │
│  Client Portal  │      portal.hsbc.com         │  HSBC SSO/MFA   │
│   (Service      │──────────────────────────────>│  (Identity      │
│   Provider)     │                               │   Provider)     │
│                 │<──────────────────────────────│                 │
│  GCP App Engine │   2. Redirect to SSO login   │  HSBC Internal  │
│                 │                               │   or Azure AD   │
│                 │   3. User authenticates       │                 │
│                 │      (email/password + MFA)   │                 │
│                 │                               │                 │
│                 │<──────────────────────────────│                 │
│                 │   4. SAML Assertion (token)  │                 │
│                 │                               │                 │
│                 │   5. User session created    │                 │
│                 │      (roles, permissions)    │                 │
└─────────────────┘                               └─────────────────┘
```

**User Types:**
1. **Internal Staff:** HSBC employees (Portfolio Directors, Operations, Client Relations)
   - Authenticate via HSBC corporate SSO (HSBC Active Directory or Azure AD)
   - MFA required: SMS OTP, authenticator app, or hardware token

2. **External Clients:** Institutional investors (CFOs, Treasurers)
   - Authenticate via HSBC client portal SSO (separate identity repository or federated identity)
   - MFA required: Email OTP, SMS OTP, or authenticator app

---

## Business Context

### Current State (Without Portal)

**Internal Staff Authentication:**
- Staff access HSBC internal systems (Clearwater, Qlik, Appian) via separate logins
- Each system has own authentication (LDAP, local accounts, or SSO)
- Password fatigue (multiple passwords to remember)
- No unified session (logging into Clearwater doesn't grant access to Qlik)

**Client Authentication:**
- Clients have no digital self-service access to HSBC AM
- All client interactions via email, phone, or in-person meetings
- No secure client portal for viewing performance, documents, or billing

### Pain Points

**For Internal Staff:**
- Must remember multiple passwords (or use password manager)
- Must re-authenticate when switching between systems (Clearwater → Qlik → Appian)
- Password reset process time-consuming (IT helpdesk involvement)
- No seamless experience across HSBC AM systems

**For Clients:**
- No self-service access to investment data
- Must wait for Client Relations to send reports via email
- Email not secure for sensitive financial data
- No transparency into mandate status, documents, or billing

**For IT Security:**
- Difficult to enforce consistent security policies across systems
- No centralized audit trail of user access
- Password policies vary by system (some weak, some strong)
- MFA adoption inconsistent (some systems support, some don't)

### Desired Future State (With SSO/MFA)

**Unified Authentication:**
- Single login grants access to portal and all integrated systems (Clearwater, Qlik, Appian, Seismic)
- Users authenticate once per session (SSO)
- Strong MFA required for all users (internal and external)

**Role-Based Access Control:**
- User roles defined centrally (Portfolio Director, Client Relations, Operations Manager, Client)
- Permissions enforced consistently across portal and integrated systems
- Easy role management (add/remove users, update permissions)

**Security and Compliance:**
- MFA mandatory for all users (HSBC security policy)
- Session timeout enforced (30 minutes inactivity)
- Audit trail of all authentication events (login, logout, failed attempts)
- Compliance with HSBC security standards and regulatory requirements

**Client Self-Service:**
- Clients can securely log in to portal
- Clients see only their own data (row-level security enforced)
- Clients can reset passwords self-service (reduce helpdesk calls)

---

## Integration Architecture

### SAML 2.0 SSO Flow

**SAML Terminology:**
- **Service Provider (SP):** Client Portal (requesting authentication)
- **Identity Provider (IdP):** HSBC SSO/MFA system (providing authentication)
- **SAML Assertion:** Signed XML document containing user identity and attributes

**Authentication Flow:**

1. **User Navigates to Portal:**
   - User opens browser: `https://portal.hsbc.com`
   - Portal checks for valid session cookie
   - No session found → Redirect to HSBC SSO

2. **Redirect to Identity Provider (IdP):**
   - Portal constructs SAML AuthnRequest:
     ```xml
     <samlp:AuthnRequest xmlns:samlp="urn:oasis:names:tc:SAML:2.0:protocol"
                         ID="req_abc123"
                         Version="2.0"
                         IssueInstant="2025-10-23T10:00:00Z"
                         Destination="https://sso.hsbc.com/saml/login"
                         AssertionConsumerServiceURL="https://portal.hsbc.com/saml/acs">
       <saml:Issuer>https://portal.hsbc.com</saml:Issuer>
     </samlp:AuthnRequest>
     ```
   - Portal redirects user to HSBC SSO: `https://sso.hsbc.com/saml/login?SAMLRequest=...`

3. **User Authenticates at IdP:**
   - User sees HSBC SSO login page
   - **Internal Staff:** Enter HSBC email (sarah.chen@hsbc.com) and corporate password
   - **External Clients:** Enter client portal username (john.smith@client.com) and password
   - IdP validates credentials

4. **Multi-Factor Authentication (MFA):**
   - IdP prompts for second factor:
     - **SMS OTP:** Enter 6-digit code sent via SMS
     - **Authenticator App:** Enter TOTP code from app (Google Authenticator, Microsoft Authenticator)
     - **Hardware Token:** Enter code from RSA SecurID token
   - User enters MFA code
   - IdP validates MFA code

5. **IdP Issues SAML Assertion:**
   - IdP generates signed SAML assertion:
     ```xml
     <samlp:Response xmlns:samlp="urn:oasis:names:tc:SAML:2.0:protocol"
                     ID="resp_xyz789"
                     InResponseTo="req_abc123"
                     Version="2.0"
                     IssueInstant="2025-10-23T10:01:00Z">
       <saml:Issuer>https://sso.hsbc.com</saml:Issuer>
       <samlp:Status>
         <samlp:StatusCode Value="urn:oasis:names:tc:SAML:2.0:status:Success"/>
       </samlp:Status>
       <saml:Assertion>
         <saml:Subject>
           <saml:NameID>sarah.chen@hsbc.com</saml:NameID>
         </saml:Subject>
         <saml:AttributeStatement>
           <saml:Attribute Name="email">
             <saml:AttributeValue>sarah.chen@hsbc.com</saml:AttributeValue>
           </saml:Attribute>
           <saml:Attribute Name="name">
             <saml:AttributeValue>Sarah Chen</saml:AttributeValue>
           </saml:Attribute>
           <saml:Attribute Name="roles">
             <saml:AttributeValue>Portfolio Director</saml:AttributeValue>
             <saml:AttributeValue>APAC Equities Team</saml:AttributeValue>
           </saml:Attribute>
           <saml:Attribute Name="department">
             <saml:AttributeValue>Asset Management</saml:AttributeValue>
           </saml:Attribute>
         </saml:AttributeStatement>
       </saml:Assertion>
       <Signature>...</Signature>
     </samlp:Response>
     ```
   - IdP redirects user back to portal: `https://portal.hsbc.com/saml/acs` (POST SAML Response)

6. **Portal Validates SAML Assertion:**
   - Portal receives SAML Response
   - Portal validates signature (using IdP's public certificate)
   - Portal extracts user identity and attributes (email, name, roles)
   - Portal queries portal database for user permissions (or creates user if first login)

7. **Portal Creates Session:**
   - Portal generates session ID
   - Portal sets session cookie: `HSBC_PORTAL_SESSION=abc123xyz789` (HttpOnly, Secure, SameSite=Lax)
   - Portal stores session data (user ID, email, roles, permissions, session expiry)
   - Portal redirects user to homepage: `https://portal.hsbc.com/dashboard`

8. **User Accesses Portal:**
   - User sees portal dashboard
   - User can navigate to any portal page (Client Profiles, Analytics, Documents)
   - Portal checks session cookie on each request
   - Portal enforces RBAC (user roles determine accessible features)

---

## Use Cases

### Use Case 1: Internal Staff Login (HSBC Employee)

**Actor:** Sarah Chen (Portfolio Director)
**Goal:** Log into portal using HSBC corporate SSO credentials
**Frequency:** Daily (once per session)
**Priority:** Critical

**Preconditions:**
- Sarah has HSBC corporate email account (sarah.chen@hsbc.com)
- Sarah has HSBC MFA configured (authenticator app)
- Portal SAML integration with HSBC SSO is operational

**Main Flow:**

1. **Navigate to Portal:**
   - Sarah opens browser and goes to: `https://portal.hsbc.com`
   - Portal detects no session cookie
   - Portal redirects to HSBC SSO: `https://sso.hsbc.com/saml/login?SAMLRequest=...`

2. **HSBC SSO Login Page:**
   - Sarah sees HSBC branded login page
   - Login form: Email [sarah.chen@hsbc.com] | Password [••••••••]
   - Sarah enters corporate email and password
   - Sarah clicks "Sign In" button

3. **MFA Challenge:**
   - HSBC SSO validates password (correct)
   - HSBC SSO prompts for MFA: "Enter code from Microsoft Authenticator app"
   - Sarah opens Authenticator app on phone
   - Sarah reads 6-digit code: 123456
   - Sarah enters code in MFA form
   - Sarah clicks "Verify" button

4. **MFA Validation:**
   - HSBC SSO validates TOTP code (correct)
   - HSBC SSO generates SAML assertion with Sarah's identity and roles
   - HSBC SSO redirects Sarah back to portal with SAML Response (POST)

5. **Portal Session Creation:**
   - Portal receives SAML Response
   - Portal validates SAML signature (authentic)
   - Portal extracts user data: Email: sarah.chen@hsbc.com, Name: Sarah Chen, Roles: [Portfolio Director, APAC Equities Team]
   - Portal queries portal database:
     - User exists? Yes → Load user permissions
     - User exists? No → Create new user record (first login)
   - Portal creates session: Session ID: abc123, User: Sarah Chen, Roles: [Portfolio Director], Expiry: 10:30am (30 min)
   - Portal sets session cookie
   - Portal redirects to dashboard: `https://portal.hsbc.com/dashboard`

6. **Portal Dashboard:**
   - Sarah sees portal homepage
   - Welcome message: "Welcome, Sarah Chen"
   - Dashboard displays: Recent clients, KPI cards, Quick actions
   - Sarah can navigate to: Clients, Analytics, Documents, Admin (if authorized)

7. **Session Active:**
   - Sarah's session remains active for 30 minutes (configurable)
   - Each page request validates session cookie
   - If Sarah inactive for 30 minutes → Session expires → Must re-authenticate

**Acceptance Criteria:**
- [ ] Portal redirects to HSBC SSO for authentication (no local login form)
- [ ] HSBC SSO login page displayed with HSBC branding
- [ ] MFA challenge required (SMS, authenticator app, or hardware token)
- [ ] SAML assertion validated by portal (signature check)
- [ ] User session created with roles and permissions from SAML attributes
- [ ] Portal dashboard displays after successful authentication
- [ ] Session cookie set with appropriate security flags (HttpOnly, Secure, SameSite)

---

### Use Case 2: External Client Login

**Actor:** John Smith (Client - ABC Corporation)
**Goal:** Log into portal using client portal credentials
**Frequency:** Weekly
**Priority:** High

**Preconditions:**
- John has client portal account (john.smith@client.com)
- John has email-based MFA configured
- Portal SAML integration supports external clients (separate IdP or federated identity)

**Main Flow:**

1. **Navigate to Portal:**
   - John opens browser: `https://portal.hsbc.com`
   - Portal detects no session cookie
   - Portal displays login page with option: "HSBC Staff Login" | "Client Login"

2. **Select Client Login:**
   - John clicks "Client Login" button
   - Portal redirects to client SSO: `https://client-sso.hsbc.com/saml/login?SAMLRequest=...`

3. **Client SSO Login Page:**
   - John sees HSBC Asset Management client login page
   - Login form: Email [john.smith@client.com] | Password [••••••••]
   - John enters email and password
   - John clicks "Sign In" button

4. **Email-Based MFA:**
   - Client SSO validates password (correct)
   - Client SSO sends OTP to john.smith@client.com
   - Email subject: "HSBC Portal Login - Verification Code: 789012"
   - John checks email inbox
   - John reads 6-digit code: 789012
   - John enters code in MFA form
   - John clicks "Verify" button

5. **MFA Validation:**
   - Client SSO validates OTP code (correct)
   - Client SSO generates SAML assertion:
     - Email: john.smith@client.com
     - Name: John Smith
     - Roles: [Client]
     - ClientID: CLIENT-12345 (ABC Corporation)
   - Client SSO redirects back to portal with SAML Response

6. **Portal Session Creation:**
   - Portal validates SAML signature
   - Portal extracts: Email, Name, Roles: [Client], ClientID: CLIENT-12345
   - Portal queries database:
     - User exists? Yes → Load client profile
     - Client profile includes: Allowed Mandates: [MANDATE-67890, MANDATE-11111]
   - Portal creates session with client context (ClientID, allowed mandates)
   - Portal redirects to client dashboard

7. **Client Dashboard:**
   - John sees client-specific dashboard
   - Welcome message: "Welcome, John Smith (ABC Corporation)"
   - Dashboard displays: Portfolio summary, Recent documents, Performance charts
   - John can navigate to: Performance, Holdings, Documents, Billing
   - John CANNOT access: Admin features, Other clients' data

**Acceptance Criteria:**
- [ ] Portal provides separate login option for clients vs internal staff
- [ ] Client SSO login page displayed (different from internal staff SSO)
- [ ] Email-based MFA supported for clients (SMS optional)
- [ ] SAML assertion includes ClientID for row-level security
- [ ] Client session created with restricted permissions (Client role)
- [ ] Client dashboard displays only client's own data (row-level security enforced)
- [ ] Clients cannot access admin features or other clients' data

---

### Use Case 3: Session Timeout and Re-Authentication

**Actor:** Michelle Lee (Client Relations Manager)
**Goal:** Understand session timeout behavior and re-authentication process
**Frequency:** Daily (if inactive for extended period)
**Priority:** Medium

**Preconditions:**
- Michelle is logged into portal
- Session timeout configured: 30 minutes of inactivity

**Main Flow:**

1. **Active Session:**
   - Michelle logs in at 10:00 AM
   - Session expiry set: 10:30 AM (30 minutes)
   - Michelle views client profiles, reads documents (active usage)
   - Each page request extends session expiry (sliding window)

2. **Inactivity Period:**
   - 10:15 AM: Michelle steps away from desk (phone call, meeting)
   - No page requests for 20 minutes
   - Session still valid (within 30-minute window)

3. **Session Timeout Warning:**
   - 10:28 AM: Michelle returns to desk
   - Portal displays warning modal: "⚠️ Your session will expire in 2 minutes due to inactivity. Click Continue to stay logged in."
   - Buttons: [Logout] [Continue]

4. **Extend Session:**
   - Michelle clicks "Continue" button
   - Portal sends heartbeat request to backend
   - Backend extends session expiry: 10:58 AM (new 30 min window)
   - Warning modal closes

5. **Session Expiration (Alternative):**
   - If Michelle doesn't click "Continue"
   - Session expires at 10:30 AM
   - Michelle tries to navigate to another page
   - Portal detects expired session cookie
   - Portal displays error: "Your session has expired. Please log in again."
   - Portal redirects to HSBC SSO login

6. **Re-Authentication:**
   - Michelle re-enters credentials at HSBC SSO
   - Michelle completes MFA
   - Portal creates new session
   - Michelle redirected back to page she was trying to access (deep link preserved)

**Acceptance Criteria:**
- [ ] Session timeout enforced after 30 minutes of inactivity (configurable)
- [ ] Session timeout warning displayed 2 minutes before expiry
- [ ] "Continue" button extends session (sliding window)
- [ ] Expired session redirects to login page with session expired message
- [ ] After re-authentication, user returned to page they were accessing (deep link)

---

### Use Case 4: Logout (User-Initiated)

**Actor:** Sarah Chen (Portfolio Director)
**Goal:** Securely log out of portal when finished working
**Frequency:** Daily (end of work session)
**Priority:** Medium

**Preconditions:**
- Sarah is logged into portal with active session

**Main Flow:**

1. **Initiate Logout:**
   - Sarah clicks username dropdown in portal header
   - Menu displays: "My Profile" | "Settings" | "Logout"
   - Sarah clicks "Logout"

2. **Portal Destroys Session:**
   - Portal backend receives logout request
   - Portal deletes session from session store (Redis/database)
   - Portal clears session cookie: `Set-Cookie: HSBC_PORTAL_SESSION=; Max-Age=0; HttpOnly; Secure`

3. **Redirect to Logout Confirmation:**
   - Portal displays logout confirmation page:
     - "You have been successfully logged out."
     - "To log in again, click here: [Login]"
   - Portal provides link to HSBC SSO logout (optional): `https://sso.hsbc.com/logout`

4. **IdP Single Logout (Optional):**
   - If SAML Single Logout (SLO) configured:
     - Portal sends SAML LogoutRequest to HSBC SSO
     - HSBC SSO destroys user's SSO session
     - User logged out of all HSBC systems (portal, Qlik, Appian)

**Acceptance Criteria:**
- [ ] "Logout" button in portal header
- [ ] Portal session destroyed on logout
- [ ] Session cookie cleared
- [ ] Logout confirmation page displayed
- [ ] SAML Single Logout (SLO) supported (if required by HSBC security policy)

---

### Use Case 5: Failed Authentication Attempts

**Actor:** Malicious User
**Goal:** Attempt to brute-force login (security scenario)
**Frequency:** Continuous (security threat)
**Priority:** Critical

**Preconditions:**
- Malicious user attempts to guess passwords
- HSBC SSO has account lockout policy

**Main Flow:**

1. **Invalid Password Attempt:**
   - Malicious user enters: Email: sarah.chen@hsbc.com, Password: wrongpassword
   - HSBC SSO validates password (incorrect)
   - HSBC SSO increments failed login counter for user account
   - HSBC SSO displays error: "Invalid email or password. Please try again."

2. **Repeated Failed Attempts:**
   - Malicious user tries 4 more times (total: 5 failed attempts)
   - HSBC SSO detects threshold exceeded (policy: 5 failed attempts)

3. **Account Lockout:**
   - HSBC SSO locks user account temporarily
   - HSBC SSO displays error: "🔒 Account locked due to multiple failed login attempts. Please contact IT helpdesk or try again in 30 minutes."
   - HSBC SSO sends alert email to user (sarah.chen@hsbc.com): "Your account was locked due to suspicious login activity."

4. **Security Monitoring:**
   - HSBC SSO logs all failed login attempts (timestamp, IP address, user agent)
   - Security team monitors failed login patterns
   - If distributed attack detected (many accounts targeted): HSBC SSO blocks offending IP ranges

5. **Account Unlock:**
   - **Option 1:** Wait 30 minutes → Account auto-unlocks
   - **Option 2:** User contacts IT helpdesk → Helpdesk manually unlocks account after identity verification

**Acceptance Criteria:**
- [ ] Failed login attempts logged with IP address, timestamp, user agent
- [ ] Account lockout enforced after 5 failed attempts (configurable)
- [ ] Account auto-unlocks after 30 minutes (configurable)
- [ ] User receives email notification of account lockout
- [ ] Security team receives alerts for suspicious patterns (multiple accounts, distributed attacks)
- [ ] Portal never displays error distinguishing "invalid email" vs "invalid password" (prevents username enumeration)

---

## Technical Implementation

### SAML Configuration

**Portal (Service Provider) Configuration:**

```yaml
# Portal SAML configuration (stored in GCP Secret Manager)
saml:
  sp:
    entity_id: "https://portal.hsbc.com"
    acs_url: "https://portal.hsbc.com/saml/acs"  # Assertion Consumer Service
    slo_url: "https://portal.hsbc.com/saml/slo"  # Single Logout Service
    certificate: |
      -----BEGIN CERTIFICATE-----
      [Portal's public certificate for signature validation]
      -----END CERTIFICATE-----
    private_key: |
      -----BEGIN PRIVATE KEY-----
      [Portal's private key for signing requests - stored in Secret Manager]
      -----END PRIVATE KEY-----

  idp:
    entity_id: "https://sso.hsbc.com"
    sso_url: "https://sso.hsbc.com/saml/login"  # SSO login endpoint
    slo_url: "https://sso.hsbc.com/saml/logout"  # SSO logout endpoint
    certificate: |
      -----BEGIN CERTIFICATE-----
      [HSBC SSO IdP public certificate for validating SAML assertions]
      -----END CERTIFICATE-----

  attributes:
    email: "http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress"
    name: "http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name"
    roles: "http://schemas.microsoft.com/ws/2008/06/identity/claims/role"
```

**HSBC SSO (Identity Provider) Configuration:**

- Register portal as trusted Service Provider
- Entity ID: `https://portal.hsbc.com`
- ACS URL: `https://portal.hsbc.com/saml/acs`
- Attributes to include in SAML assertion: email, name, roles, department, clientId (for external clients)
- Signature algorithm: SHA-256 with RSA
- Assertion validity: 5 minutes

---

## Role-Based Access Control (RBAC)

### User Roles

| Role | Description | Users | Permissions |
|------|-------------|-------|-------------|
| **Admin** | Portal administrators | IT Support, Portal Team | Full access: Manage users, configure integrations, view logs |
| **Portfolio Director** | Investment decision makers | Sarah Chen | View all clients, mandates, performance, analytics dashboards |
| **Operations Manager** | Operational oversight | David Wong | View workflows, KPIs, mandate pipeline, SLA monitoring |
| **Client Relations** | Client-facing staff | Michelle Lee | View assigned clients, manage documents, initiate workflows |
| **Risk Manager** | Risk oversight | Risk Team | View risk analytics, compliance dashboards |
| **Finance** | Billing and invoicing | Finance Team | View billing, invoices, fee schedules |
| **Marketing** | Content management | Marketing Team | Manage documents in Seismic, view usage analytics |
| **Client** | External institutional investors | John Smith | View own mandates only, performance, documents, billing (row-level security) |

### Permission Matrix

| Feature | Admin | Portfolio Director | Operations | Client Relations | Risk | Finance | Marketing | Client |
|---------|-------|-------------------|-----------|-----------------|------|---------|-----------|--------|
| View Client Profiles | ✅ All | ✅ All | ✅ All | ✅ Assigned | ✅ All | ✅ All | ❌ | ✅ Own |
| View Performance Data | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ Own |
| View Risk Analytics | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ |
| View KPI Dashboards | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| Initiate Workflows | ✅ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Approve Workflows | ✅ | ❌ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ |
| Manage Documents | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | ✅ | ❌ |
| View Billing | ✅ | ❌ | ❌ | ✅ | ❌ | ✅ | ❌ | ✅ Own |
| Admin Functions | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

---

## Non-Functional Requirements

### Security Requirements

| Requirement | Implementation |
|-------------|----------------|
| **Authentication Method** | SAML 2.0 SSO with HSBC Identity Provider |
| **Multi-Factor Authentication** | Mandatory for all users (SMS OTP, authenticator app, hardware token) |
| **Session Security** | HttpOnly, Secure, SameSite=Lax cookies |
| **Session Timeout** | 30 minutes inactivity (configurable) |
| **Password Policy** | Enforced by HSBC IdP (min 12 chars, complexity, rotation) |
| **Account Lockout** | 5 failed attempts → 30 min lockout (configurable) |
| **HTTPS/TLS** | TLS 1.3 for all traffic (no HTTP) |
| **SAML Signature** | SHA-256 with RSA, validate IdP certificate |
| **Audit Logging** | All authentication events logged (login, logout, failures) |

### Performance Requirements

| Requirement | Target |
|-------------|--------|
| **SSO Redirect Time** | < 1 second (portal → IdP redirect) |
| **SAML Assertion Validation** | < 500ms (signature check) |
| **Session Creation** | < 200ms (after SAML validation) |
| **Login to Dashboard** | < 5 seconds (end-to-end) |

---

## Open Questions

### Critical (Required for MVP)

#### 1. HSBC SSO Endpoint URLs

**Question:** What are the HSBC SSO SAML endpoint URLs (SSO login, SLO logout)?

**Impact:** Cannot configure portal SAML integration without URLs.

**Owner:** HSBC IT Security / Identity & Access Management Team
**Decision Needed By:** Week 1

---

#### 2. IdP Certificate

**Question:** What is the HSBC SSO IdP public certificate for validating SAML assertions?

**Impact:** Cannot validate SAML signatures without IdP certificate.

**Owner:** HSBC IT Security / IAM Team
**Decision Needed By:** Week 1

---

#### 3. SAML Attributes

**Question:** What SAML attributes does HSBC SSO provide in assertions (email, name, roles, department)?

**Impact:** Portal needs to know which attributes to extract for user identity and RBAC.

**Owner:** HSBC IT Security / IAM Team
**Decision Needed By:** Week 1

---

#### 4. External Client SSO

**Question:** How do external clients authenticate? Separate IdP or federated identity?

**Impact:** Determines client login flow and configuration.

**Owner:** HSBC IT Security / IAM Team
**Decision Needed By:** Week 2

---

#### 5. MFA Methods

**Question:** Which MFA methods are supported for internal staff and clients (SMS, app, hardware token)?

**Impact:** Affects user experience and helpdesk procedures.

**Owner:** HSBC IT Security / IAM Team
**Decision Needed By:** Week 1

---

## Success Criteria

**Functional Success:**
- [ ] Internal staff can log in using HSBC corporate SSO
- [ ] External clients can log in using client portal SSO
- [ ] MFA required and enforced for all users
- [ ] User roles extracted from SAML assertion
- [ ] RBAC enforced (Portfolio Directors see all clients, Clients see only own data)
- [ ] Session timeout enforced (30 minutes inactivity)
- [ ] Logout destroys session and clears cookies
- [ ] Failed login attempts locked out after 5 attempts

**Security Success:**
- [ ] SAML signatures validated correctly
- [ ] Session cookies secured (HttpOnly, Secure, SameSite)
- [ ] All authentication events logged (audit trail)
- [ ] No sensitive data in URL parameters or logs

**Performance Success:**
- [ ] Login to dashboard < 5 seconds (end-to-end)
- [ ] SSO redirect < 1 second

---

## Next Steps

### Week 1 Actions (Critical Path)

1. **Obtain HSBC SSO Configuration**
   - **Owner:** Wilson TAI / HSBC IT Security
   - **Deliverable:** SSO endpoint URLs, IdP certificate, SAML attribute mappings

2. **Register Portal with HSBC SSO**
   - **Owner:** HSBC IT Security / IAM Team
   - **Deliverable:** Portal registered as trusted Service Provider in HSBC SSO

3. **Configure Portal SAML**
   - **Owner:** Backend Developer
   - **Deliverable:** Portal SAML library configured, test authentication in dev environment

### Week 2 Actions

4. **Test SSO Authentication**
   - **Owner:** QA Team
   - **Deliverable:** SSO login tested with internal staff accounts, MFA verified

5. **Configure External Client SSO**
   - **Owner:** HSBC IT Security / Backend Developer
   - **Deliverable:** Client login flow configured and tested

6. **Implement RBAC**
   - **Owner:** Backend Developer
   - **Deliverable:** User roles enforced, permission checks on all routes

---

**END OF DOCUMENT**

**Document Status:** Draft v1.0 - Ready for stakeholder review

**Next Review:** Week 1 (immediate priority for MVP foundation)

**Sign-Off Required From:**
- Wilson C W TAI (Lead Solution Architect)
- HSBC IT Security Team Lead
- HSBC Identity & Access Management Team
