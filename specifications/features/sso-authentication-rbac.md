---
# Jira/Confluence Metadata
confluence:
  space: HSBCSPEC
  parent: Feature Specifications
  labels: [feature-spec, mvp, security, authentication]

jira:
  project: HSBC
  issue_type: Epic
  components: [Security, Backend]
  labels: [feature, mvp, security, authentication]
  custom_fields:
    deliverable: "D1.1"
    work_package: "WP1"
    complexity: 7
    estimated_hours: 80

# Document Metadata
title: "Feature: SSO Authentication and Role-Based Access Control"
status: approved
version: 1.0
author: Security Team
created: 2025-09-20
last_updated: 2025-10-07
reviewers: [Security Officer, Technical Lead, Compliance Officer]
related_docs:
  - specifications/architecture/system-overview
  - requirements/functional-requirements/authentication-authorization
  - specifications/architecture/adrs/adr-003-authentication-strategy
---

# Feature: SSO Authentication and Role-Based Access Control

## Overview

Implement secure authentication via HSBC DSP Staff OpenAM with JWT tokens and comprehensive role-based access control (RBAC) system. This feature provides the security foundation for the entire portal, ensuring only authorized users can access client data based on their roles and mandates.

**Status:** Approved
**Target Release:** MVP Phase 1
**Priority:** Critical

---

## Business Context

### Problem Statement

The HSBC Client Portal handles sensitive financial data and must ensure:
- Only authenticated HSBC staff can access the system
- Users can only view and modify data they're authorized to access
- All access is logged for audit and compliance
- Session management is secure with automatic timeout
- Integration with existing HSBC identity infrastructure (OpenAM, Entra ID)

Without proper authentication and authorization, the portal cannot meet HSBC's security standards or regulatory requirements.

### User Stories

- **As a** Portfolio Director
  **I want to** log in once with my HSBC credentials
  **So that** I can access all portal features without multiple logins

- **As a** Security Officer
  **I want to** ensure users only see data for their assigned clients
  **So that** we maintain data segregation and confidentiality

- **As a** System Administrator
  **I want to** manage user roles and permissions centrally
  **So that** I can quickly grant or revoke access as needed

- **As a** Compliance Officer
  **I want to** see complete audit logs of authentication and authorization events
  **So that** I can demonstrate compliance during regulatory reviews

### Success Metrics

- **Authentication Success Rate:** > 99.5% (excluding invalid credentials)
- **Session Management:** Zero unauthorized session hijacking incidents
- **Performance:** Login complete in < 3 seconds (p95)
- **Audit Coverage:** 100% of auth events logged
- **User Satisfaction:** < 5% login issues reported

### Acceptance Criteria

- [ ] Users authenticate via HSBC DSP Staff OpenAM
- [ ] JWT tokens issued with 30-minute expiration
- [ ] Automatic token refresh without user interaction
- [ ] Four roles implemented: Viewer, Approver, Operations, Admin
- [ ] Document-level access control based on client/mandate assignment
- [ ] All authentication events logged to audit system
- [ ] Session timeout after 30 minutes of inactivity
- [ ] Integration with Entra ID for role/group information

---

## Technical Specification

### System Architecture

**Components Involved:**
- **Frontend (React)** - Login UI, session management, auth state
- **API Gateway (Kong)** - Token validation, request authentication
- **Auth Service (Cloud Run)** - Token management, user profile
- **OpenAM WebAgent** - SSO integration
- **Entra ID** - Role and group synchronization
- **RBAC Service (Cloud Run)** - Permission evaluation
- **Audit Service (Stackdriver)** - Authentication event logging

**Integration Points:**
- HSBC DSP Staff OpenAM - Primary authentication
- Entra ID (Azure AD) - Role and group information
- HSBC Identity Bridge - Federated identity management
- Kong Gateway - Request authentication and routing

**Authentication Flow:**
```
User → Portal UI → OpenAM WebAgent → OpenAM DSP
  ↓
AMToken received
  ↓
Auth Service (exchange for JWT)
  ↓
JWT stored in browser (httpOnly cookie)
  ↓
All API requests include JWT
  ↓
Kong validates JWT
  ↓
RBAC Service checks permissions
  ↓
API processes request
```

### Data Model

#### Entities

**Entity Name:** `User`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| user_id | UUID | Yes | Primary key | Unique |
| hsbc_id | String | Yes | HSBC employee ID | Unique, max 50 chars |
| email | String | Yes | User email | Valid email format |
| display_name | String | Yes | User's full name | Max 255 chars |
| role | Enum | Yes | Primary role | Viewer, Approver, Operations, Admin |
| status | Enum | Yes | Account status | active, suspended, disabled |
| last_login | Timestamp | No | Last successful login | Auto-updated |
| created_at | Timestamp | Yes | Account creation | Auto-generated |
| updated_at | Timestamp | Yes | Last update | Auto-generated |

**Entity Name:** `UserClientAccess`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| access_id | UUID | Yes | Primary key | Unique |
| user_id | UUID | Yes | Foreign key to User | Valid user |
| client_id | UUID | Yes | Foreign key to Client | Valid client |
| access_level | Enum | Yes | Access level | read, write, admin |
| granted_by | UUID | Yes | User who granted access | Valid user |
| granted_at | Timestamp | Yes | When access granted | Auto-generated |
| expires_at | Timestamp | No | Access expiration | Optional |

**Entity Name:** `AuthSession`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| session_id | UUID | Yes | Primary key | Unique |
| user_id | UUID | Yes | Foreign key to User | Valid user |
| jwt_token | String | Yes | JWT token (hashed) | Hashed, not plaintext |
| refresh_token | String | Yes | Refresh token (hashed) | Hashed, not plaintext |
| ip_address | String | Yes | Client IP | Valid IP |
| user_agent | String | Yes | Browser/client info | Max 500 chars |
| created_at | Timestamp | Yes | Session start | Auto-generated |
| last_activity | Timestamp | Yes | Last request time | Auto-updated |
| expires_at | Timestamp | Yes | Session expiration | 30 min from last activity |

**Entity Name:** `AuthEvent`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| event_id | UUID | Yes | Primary key | Unique |
| user_id | UUID | No | User (if authenticated) | Valid user or null |
| event_type | Enum | Yes | Type of event | login, logout, token_refresh, access_denied, etc. |
| success | Boolean | Yes | Event succeeded | true/false |
| ip_address | String | Yes | Client IP | Valid IP |
| user_agent | String | Yes | Browser info | Max 500 chars |
| error_message | String | No | Error if failed | Max 1000 chars |
| timestamp | Timestamp | Yes | Event time | Auto-generated |

#### Relationships

- `User` has many `UserClientAccess` (one-to-many)
- `User` has many `AuthSession` (one-to-many)
- `User` has many `AuthEvent` (one-to-many)
- `Client` has many `UserClientAccess` (one-to-many)

### API Contracts

#### Endpoint 1: Initiate SSO Login

**Method:** `GET`
**Path:** `/auth/login`
**Authentication:** Not required (public endpoint)
**Authorization:** None

**Query Parameters:**
```
redirect_url: "/dashboard" (optional - where to redirect after login)
```

**Response (302 Redirect):**
```
Location: https://openam.hsbc.com/sso/UI/Login?...
Set-Cookie: sso_state=xxxxx; HttpOnly; Secure; SameSite=Strict
```

**Error Responses:**
- `500 Internal Server Error` - OpenAM unavailable
- `503 Service Unavailable` - System maintenance

#### Endpoint 2: SSO Callback

**Method:** `GET`
**Path:** `/auth/callback`
**Authentication:** Not required (SSO callback)
**Authorization:** None

**Query Parameters:**
```
token: "AMToken from OpenAM"
state: "sso_state value"
```

**Process:**
1. Validate state parameter
2. Exchange AMToken for user profile from OpenAM
3. Retrieve user roles from Entra ID
4. Create or update User record
5. Generate JWT token
6. Create AuthSession
7. Log authentication event
8. Set JWT cookie
9. Redirect to application

**Response (302 Redirect):**
```
Location: /dashboard
Set-Cookie: auth_token=jwt...; HttpOnly; Secure; SameSite=Strict; Max-Age=1800
Set-Cookie: refresh_token=refresh...; HttpOnly; Secure; SameSite=Strict; Max-Age=604800
```

**Error Responses:**
- `401 Unauthorized` - Invalid or expired AMToken
- `403 Forbidden` - User not authorized for portal
- `500 Internal Server Error` - Token exchange failed

#### Endpoint 3: Get Current User

**Method:** `GET`
**Path:** `/auth/me`
**Authentication:** Required (JWT)
**Authorization:** Any authenticated user

**Request Headers:**
```
Cookie: auth_token=jwt...
```

**Response (200 OK):**
```json
{
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "hsbc_id": "EMP123456",
  "email": "john.doe@hsbc.com",
  "display_name": "John Doe",
  "role": "operations",
  "permissions": {
    "documents": ["read", "write", "upload"],
    "mandates": ["read"],
    "reports": ["read", "generate"],
    "admin": []
  },
  "client_access": [
    {
      "client_id": "client-uuid-1",
      "client_name": "HSBC Life Fund A",
      "access_level": "write"
    },
    {
      "client_id": "client-uuid-2",
      "client_name": "HSBC Private Banking Portfolio",
      "access_level": "read"
    }
  ],
  "last_login": "2025-10-07T12:30:00Z",
  "session_expires_at": "2025-10-07T13:00:00Z"
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid or expired JWT
- `500 Internal Server Error` - Database error

#### Endpoint 4: Refresh Token

**Method:** `POST`
**Path:** `/auth/refresh`
**Authentication:** Required (refresh token)
**Authorization:** Any authenticated user

**Request Headers:**
```
Cookie: refresh_token=refresh...
```

**Response (200 OK):**
```json
{
  "message": "Token refreshed successfully",
  "expires_at": "2025-10-07T13:30:00Z"
}
```

**Response Cookies:**
```
Set-Cookie: auth_token=new_jwt...; HttpOnly; Secure; SameSite=Strict; Max-Age=1800
```

**Error Responses:**
- `401 Unauthorized` - Invalid or expired refresh token
- `500 Internal Server Error` - Token generation failed

#### Endpoint 5: Logout

**Method:** `POST`
**Path:** `/auth/logout`
**Authentication:** Required (JWT)
**Authorization:** Any authenticated user

**Request Headers:**
```
Cookie: auth_token=jwt...
```

**Response (200 OK):**
```json
{
  "message": "Logged out successfully"
}
```

**Response Cookies:**
```
Set-Cookie: auth_token=; Max-Age=0
Set-Cookie: refresh_token=; Max-Age=0
```

**Side Effects:**
- AuthSession invalidated in database
- Logout event logged
- OpenAM session terminated (optional)

**Error Responses:**
- `401 Unauthorized` - Invalid token
- `500 Internal Server Error` - Logout failed

#### Endpoint 6: Check Permission

**Method:** `POST`
**Path:** `/auth/check-permission`
**Authentication:** Required (JWT)
**Authorization:** Service-to-service (internal only)

**Request Body:**
```json
{
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "resource_type": "document",
  "resource_id": "document-uuid",
  "action": "read"
}
```

**Response (200 OK):**
```json
{
  "allowed": true,
  "reason": "User has read access to client",
  "client_id": "client-uuid",
  "access_level": "write"
}
```

**Error Responses:**
- `403 Forbidden` - Permission denied
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Permission check failed

### Frontend Components

#### Component 1: LoginPage

**Purpose:** SSO login initiation page
**Location:** `src/pages/LoginPage.tsx`

**Props:** None

**State:**
- `isRedirecting` - Whether redirecting to OpenAM

**User Flow:**
1. User navigates to portal
2. If not authenticated, redirected to /login
3. Page displays "Redirecting to HSBC Login..."
4. Automatic redirect to OpenAM SSO
5. User authenticates in OpenAM
6. Redirect back to /auth/callback
7. Redirect to dashboard

#### Component 2: AuthProvider

**Purpose:** React context provider for authentication state
**Location:** `src/contexts/AuthContext.tsx`

**Context Values:**
- `user` - Current user object or null
- `isAuthenticated` - Boolean
- `isLoading` - Loading state
- `permissions` - User permissions object
- `hasPermission(resource, action)` - Permission check function
- `login()` - Initiate login
- `logout()` - Logout user
- `refreshToken()` - Refresh JWT

**Usage:**
```typescript
const { user, isAuthenticated, hasPermission, logout } = useAuth();

if (hasPermission('document', 'write')) {
  // Show upload button
}
```

#### Component 3: ProtectedRoute

**Purpose:** Route wrapper that requires authentication
**Location:** `src/components/ProtectedRoute.tsx`

**Props:**
- `children` (ReactNode) - Components to render if authenticated
- `requiredRole` (string, optional) - Minimum role required
- `requiredPermission` (object, optional) - Specific permission required

**User Flow:**
1. User navigates to protected route
2. Component checks authentication status
3. If not authenticated, redirect to /login
4. If authenticated but lacks permission, show 403 error
5. If authorized, render children

**Usage:**
```typescript
<ProtectedRoute requiredRole="operations">
  <DocumentUpload />
</ProtectedRoute>
```

#### Component 4: SessionTimeoutWarning

**Purpose:** Modal warning about impending session timeout
**Location:** `src/components/SessionTimeoutWarning.tsx`

**Props:**
- `warningThreshold` (number) - Minutes before timeout to show warning

**State:**
- `showWarning` - Whether to display warning
- `remainingTime` - Seconds until timeout

**User Flow:**
1. System monitors session expiration
2. At 5 minutes before timeout, show modal
3. User can click "Stay Logged In" to refresh token
4. User can click "Logout" to end session
5. If no action, auto-logout at timeout

### Wireframes / Mockups

[Link to Figma Design - Authentication Flows](https://figma.com/file/hsbc-portal-auth)

---

## Security Requirements

### Authentication & Authorization

- **Authentication Method:**
  - Primary: SSO via HSBC DSP Staff OpenAM
  - Token Type: JWT (RS256 signing)
  - Token Expiration: 30 minutes
  - Refresh Token: 7 days (httpOnly, secure cookie)

- **Session Management:**
  - Idle timeout: 30 minutes
  - Absolute timeout: 8 hours
  - Session binding: IP address + user agent (optional strict mode)
  - Concurrent sessions: Maximum 3 per user

- **Required Roles:**
  - `viewer` - Read-only access to assigned clients
  - `approver` - Read access + approval actions
  - `operations` - Full data operations (upload, edit, delete)
  - `admin` - Full system administration

### Data Protection

- **Token Security:**
  - JWT stored in httpOnly, secure, SameSite=Strict cookie
  - No JWT in localStorage or sessionStorage
  - Refresh token stored separately
  - Tokens signed with RS256 (asymmetric)
  - Token rotation on refresh

- **Secret Management:**
  - Private keys stored in GCP Secret Manager
  - Keys rotated every 90 days
  - Separate keys per environment

- **Session Security:**
  - Session tokens hashed before database storage
  - Session fixation prevention
  - CSRF tokens on all state-changing operations

### Threat Mitigation

| Threat | Mitigation |
|--------|------------|
| Session Hijacking | HttpOnly cookies, secure transmission, IP binding |
| Token Theft | Short expiration, secure storage, rotation |
| Brute Force | Rate limiting (5 attempts per minute), account lockout |
| Session Fixation | New session ID on authentication |
| CSRF | SameSite cookies, CSRF tokens |
| XSS | Content Security Policy, input sanitization |
| Man-in-the-Middle | TLS 1.2+, HSTS headers |
| Replay Attacks | Short-lived tokens, nonce validation |

### Audit & Compliance

- **Logging Requirements:**
  - All login attempts (success and failure)
  - All logout events
  - Token issuance and refresh
  - Permission denials
  - Session timeouts
  - Role changes
  - Access control modifications

- **Log Contents:**
  - User ID and HSBC ID
  - Timestamp (ISO 8601, UTC)
  - IP address
  - User agent
  - Event type
  - Success/failure status
  - Error details (if failed)

- **Compliance:**
  - HKMA authentication requirements
  - GDPR user data protection
  - SOC 2 access control
  - Audit trail retention: 7 years

---

## Performance Requirements

### Response Times

- **Login Flow:** < 3 seconds from click to dashboard (p95)
- **Token Validation:** < 50ms (p95)
- **Permission Check:** < 100ms (p95)
- **Token Refresh:** < 500ms (p95)

### Throughput

- **Concurrent Logins:** 50 simultaneous login requests
- **Token Validations:** 1000 validations per second
- **Session Checks:** 2000 checks per second

### Scalability

- **User Capacity:** 500 concurrent authenticated users
- **Session Storage:** Redis cluster with replication
- **Token Validation:** Stateless JWT validation (horizontally scalable)
- **Caching:**
  - User permissions cached for 5 minutes
  - Role definitions cached for 1 hour
  - Client access lists cached for 15 minutes

---

## Infrastructure Requirements

### Compute Resources

- **Auth Service:** GCP Cloud Run
  - Instance: 1 vCPU, 2GB RAM
  - Auto-scaling: 2-20 instances
  - Concurrency: 80 requests per instance

- **RBAC Service:** GCP Cloud Run
  - Instance: 0.5 vCPU, 1GB RAM
  - Auto-scaling: 2-10 instances
  - Concurrency: 100 requests per instance

### Storage Requirements

- **Database:** CloudSQL PostgreSQL
  - Users, sessions, permissions
  - 10GB initial capacity
  - Daily backups

- **Cache:** Redis (Memorystore)
  - 2GB capacity
  - High availability setup
  - Used for session storage and permission cache

### Networking

- **VPN:** Required for OpenAM connection
- **Load Balancer:** HTTPS with TLS 1.2+
- **Cloud Armor:** WAF rules for auth endpoints

---

## Dependencies

### External Services

| Service | Purpose | SLA Impact | Fallback Strategy |
|---------|---------|------------|-------------------|
| HSBC OpenAM | Authentication | Critical | No fallback - service unavailable |
| Entra ID | Role/group sync | Medium | Use cached roles (1-hour cache) |
| HSBC Identity Bridge | Identity federation | Medium | Retry with exponential backoff |

### Internal Services

- **Kong API Gateway** - Required for all auth flows
- **Audit Service** - Required for logging (async queue if unavailable)
- **User Service** - Required for user profile management

### Third-Party Libraries

**Backend (Python):**
- PyJWT (v2.8.0) - JWT handling
- cryptography (v41.0.0) - Encryption
- python-jose (v3.3.0) - JOSE support
- httpx (v0.25.0) - HTTP client for OpenAM/Entra
- redis (v5.0.0) - Session storage

**Frontend (TypeScript/React):**
- React (v18.2.0) - UI framework
- React Router (v6.16.0) - Routing with auth guards
- Axios (v1.5.0) - HTTP client with interceptors
- JWT-decode (v4.0.0) - Token parsing

---

## Testing Requirements

### Unit Tests

- [ ] JWT generation and validation
- [ ] Permission evaluation logic
- [ ] Session management functions
- [ ] Token refresh logic
- [ ] RBAC rule evaluation
- [ ] Target coverage: 90%+

### Integration Tests

- [ ] OpenAM SSO flow (with mock OpenAM)
- [ ] Entra ID role sync (with mock Entra)
- [ ] Token exchange process
- [ ] Session creation and invalidation
- [ ] Permission checks across services
- [ ] Redis session storage

### Performance Tests

- [ ] Load testing: 100 concurrent logins
- [ ] Token validation at 1000 req/sec
- [ ] Permission checks at 2000 req/sec
- [ ] Session timeout handling
- [ ] Cache performance validation

### Security Tests

- [ ] Penetration testing on auth endpoints
- [ ] Token theft scenario testing
- [ ] Session hijacking attempts
- [ ] CSRF protection validation
- [ ] XSS attack prevention
- [ ] Rate limiting effectiveness
- [ ] Token expiration enforcement

### User Acceptance Testing

- [ ] Login flow with real HSBC credentials (in staging)
- [ ] Role-based access validation
- [ ] Session timeout experience
- [ ] Multi-device login testing
- [ ] Browser compatibility (Chrome, Edge, Safari)

---

## AI Build Instructions

### Reference Implementations

- **JWT Auth Pattern:** See `src/middleware/jwt_auth.py` - Standard JWT middleware
- **RBAC Pattern:** See `src/services/rbac_service.py` - Permission evaluation
- **Session Management:** See `src/services/session_service.py` - Redis-based sessions

### Step-by-Step Implementation

1. **Set up OpenAM integration**
   - Create `src/integrations/openam_client.py`
   - Implement SSO redirect and callback handling
   - Add AMToken validation
   - Test with OpenAM staging environment

2. **Implement JWT token service**
   - Create `src/services/token_service.py`
   - Implement token generation (RS256)
   - Implement token validation and parsing
   - Add refresh token logic
   - Store private keys in Secret Manager

3. **Build session management**
   - Create `src/services/session_service.py`
   - Implement Redis-based session storage
   - Add session timeout logic
   - Implement session invalidation

4. **Implement RBAC service**
   - Create `src/services/rbac_service.py`
   - Define role permissions matrix
   - Implement permission evaluation functions
   - Add client-level access checks
   - Cache permission results in Redis

5. **Create authentication middleware**
   - Create `src/middleware/auth_middleware.py`
   - Extract JWT from cookie
   - Validate token
   - Load user context
   - Attach to request object

6. **Create authorization middleware**
   - Create `src/middleware/rbac_middleware.py`
   - Check required permissions
   - Validate resource-level access
   - Return 403 if unauthorized

7. **Implement API endpoints**
   - Create router in `src/api/routers/auth.py`
   - Implement all auth endpoints
   - Add comprehensive error handling
   - Add rate limiting

8. **Build frontend auth components**
   - Create AuthContext and AuthProvider
   - Implement login/logout flows
   - Create ProtectedRoute component
   - Add session timeout warning
   - Implement token refresh interceptor

9. **Add audit logging**
   - Create `src/services/audit_service.py`
   - Log all auth events asynchronously
   - Include all required fields
   - Send to Stackdriver

10. **Write comprehensive tests**
    - Unit tests for all services
    - Integration tests for auth flows
    - Security tests for vulnerabilities
    - Performance tests for scalability

### Code Style & Patterns

- **Backend:** FastAPI with dependency injection
- **Security:** Defense in depth - multiple layers
- **Error Handling:** Never expose internal errors to users
- **Logging:** Structured logging with correlation IDs
- **Testing:** Mock external services (OpenAM, Entra)

### Common Pitfalls

- ⚠️ **Don't store JWT in localStorage** - Use httpOnly cookies
- ⚠️ **Don't skip token expiration** - Always validate exp claim
- ⚠️ **Don't use symmetric JWT signing** - Use RS256 (asymmetric)
- ⚠️ **Don't log tokens** - Extremely sensitive, never log
- ⚠️ **Don't skip CSRF protection** - Required for cookie-based auth
- ⚠️ **Don't cache permissions forever** - Use short TTL (5 minutes)
- ⚠️ **Don't ignore session invalidation** - Support forced logout

---

## Deployment

### Deployment Strategy

- **Approach:** Blue-green deployment with health checks
- **Rollback Plan:** Immediate rollback if auth failures > 1%
- **Feature Flags:** Not applicable (core functionality)

### Environment Configuration

| Environment | Config Key | Example Value |
|-------------|-----------|---------------|
| Development | OPENAM_URL | https://openam-dev.hsbc.com |
| Development | JWT_PRIVATE_KEY | [From Secret Manager] |
| Staging | OPENAM_URL | https://openam-staging.hsbc.com |
| Staging | JWT_PRIVATE_KEY | [From Secret Manager] |
| Production | OPENAM_URL | https://openam.hsbc.com |
| Production | JWT_PRIVATE_KEY | [From Secret Manager] |

### Migration Steps

1. **Deploy auth service** to staging
2. **Configure OpenAM** staging integration
3. **Test SSO flow** end-to-end
4. **Load test** with expected volumes
5. **Security review** and penetration testing
6. **Deploy to production** during maintenance window
7. **Monitor** authentication success rates

### Monitoring & Alerting

**Metrics:**
- Authentication success rate (%)
- Authentication latency (ms)
- Token validation rate
- Session creation rate
- Permission check latency
- Cache hit rate

**Alerts:**
- Auth success rate < 95% for 5 minutes
- Auth latency > 3 seconds (p95) for 5 minutes
- OpenAM connection failures > 5/minute
- Unusual login patterns (potential brute force)
- Session token theft indicators

**Dashboard:** [Link to Stackdriver Dashboard: HSBC Portal - Authentication]

---

## Review Checklist

### Technical Review

- [ ] Code follows security best practices
- [ ] All tests pass (unit, integration, security)
- [ ] No secrets in code or config files
- [ ] Token handling is secure
- [ ] Session management is robust
- [ ] RBAC logic is correct

### Security Review

- [ ] Penetration testing completed
- [ ] Vulnerability scan passed
- [ ] OWASP Top 10 addressed
- [ ] Token security validated
- [ ] Session hijacking prevented
- [ ] CSRF protection working
- [ ] Audit logging complete

### Architecture Review

- [ ] Follows zero-trust principles
- [ ] Defense in depth implemented
- [ ] Graceful degradation for external service failures
- [ ] Horizontally scalable
- [ ] Proper separation of concerns

### Compliance Review

- [ ] HKMA requirements met
- [ ] GDPR compliance validated
- [ ] Audit trail complete
- [ ] Data retention policy enforced

---

## Open Questions

None - all questions resolved during design.

---

## References

- [HSBC Technical Requirements Document](../../hsbc-tech-doc.md)
- [OpenAM Integration Guide](internal-link)
- [HSBC Security Standards v2.1](internal-link)
- [OAuth 2.0 and JWT Best Practices](https://tools.ietf.org/html/rfc8725)
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-07 | Security Team | Initial specification approved |
