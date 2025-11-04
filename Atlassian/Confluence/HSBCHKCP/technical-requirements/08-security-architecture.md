---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "08. Security Architecture"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
---

# 8. SECURITY ARCHITECTURE

**PDF Reference:** Section 8

## 8.1. Core Security Approach

**PDF Reference:** Section 8.1

**🟡 BOTH MVP & Production:** Security principles from day one

**Security Principles:**
1. **Zero Trust:** All requests authenticated and authorized
2. **Defense in Depth:** Multiple layers of security controls
3. **Least Privilege:** Minimum necessary permissions
4. **Security by Design:** Requirements built into architecture from start
5. **Compliance First:** HKMA, GDPR, HSBC policies enforced

## 8.2. Threat Model

**PDF Reference:** Section 8.2

**STRIDE Threat Model Summary:**

| Threat | 🟢 MVP Mitigation | 🔵 Production Mitigation | PDF Ref |
|--------|------------------|-------------------------|---------|
| **Spoofing** | Production SSO + MFA | Same (no change) | 8.2.1 |
| **Tampering** | Input validation, HTTPS, signed tokens | + API request signing, checksums | 8.2.2 |
| **Repudiation** | Audit logging (7-year retention) | Same (no change) | 8.2.3 |
| **Info Disclosure** | TLS 1.2+, RBAC, data masking | TLS 1.3, field-level encryption, DLP | 8.2.4 |
| **Denial of Service** | Cloud Run auto-scale, rate limiting | + Cloud Armor WAF, advanced limits | 8.2.5 |
| **Elevation of Privilege** | Least privilege RBAC, permission checks | + Regular access reviews, alerts | 8.2.6 |

**Full STRIDE Analysis:** See PDF Section 8.2

## 8.3. Security Solution Design

**PDF Reference:** Section 8.3

### 8.3.1 Authentication & Authorization

**🔴 DECISION NEEDED:** SSO Provider (Okta vs ADFS) - CRITICAL, End of Week 2

| Provider | Pros | Cons | Status |
|----------|------|------|--------|
| **Okta** | SaaS, fast setup, good docs | Monthly license cost | 🔴 TBC |
| **ADFS** | HSBC standard, no extra license | Complex setup, HSBC IT dependency | 🔴 TBC |

**Authentication Flow:**
```
1. User → Portal
2. Portal → SSO (Okta/ADFS)
3. User → Credentials + MFA
4. SSO → Token (JWT/SAML)
5. Portal → Validate token → Session
6. User → Access based on RBAC
```

**Session Management:**
- Idle timeout: 30 minutes
- Absolute timeout: 8 hours
- 🟢 MVP: In-memory or Redis
- 🔵 Production: Redis HA

**MFA Requirements:**
- 🟡 BOTH: All logins (mandatory)
- 🔵 Production: Sensitive operations (document download, report gen, user admin)

**RBAC:**
- 🟡 BOTH: 5 personas with granular permissions
- Production-ready from MVP
- API-level enforcement
- Audit logging (all auth/authz events)

### 8.3.2 Network Security

**🟢 MVP:**
- Public internet → HTTPS Load Balancer
- Load Balancer → Cloud Run (internal)
- Cloud Run → Cloud SQL (private IP)
- TLS 1.2+ for all connections
- Managed SSL certificates

**🔵 Production:**
- + Cloud Armor WAF (DDoS, OWASP Top 10)
- + Rate limiting per IP
- + Geo-restrictions (if required - APAC only)
- + VPC Service Controls
- + VPN/Cloud Interconnect for HSBC on-premise

### 8.3.3 Data Protection

**Encryption:**

| Data State | 🟢 MVP | 🔵 Production | PDF Ref |
|------------|--------|--------------|---------|
| **In Transit** | TLS 1.2+ | TLS 1.3 | 8.3.3.1 |
| **At Rest (DB)** | AES-256 (GCP-managed keys) | AES-256 (customer-managed, 90-day rotation) | 8.3.3.2 |
| **At Rest (Storage)** | AES-256 (GCP-managed) | AES-256 (customer-managed) | 8.3.3.3 |
| **Sensitive Fields** | N/A | Field-level encryption (Cloud KMS) | 8.3.3.4 |

**PII Handling:**
- 🟢 MVP: No real customer data in logs; mock data only
- 🔵 Production: Data masking in UAT; DLP policies; GDPR right-to-erasure

**Audit Logging:**
```yaml
Logged events (7-year retention):
  - User authentication (logins, logouts, MFA)
  - Authorization (permission checks, denials)
  - Data access (documents, reports, portfolios)
  - Admin actions (user provisioning, role changes)
  - Security events (failed logins, suspicious activity)

Log format:
  - Timestamp (UTC)
  - User ID
  - Action performed
  - Resource accessed
  - Result (success/failure)
  - IP address, User agent, Session ID

Protection:
  - Immutable (append-only)
  - Encrypted at rest
  - Access restricted (compliance + IT security only)
```

## 8.4. Security Patterns

**PDF Reference:** Section 8.4

**Key Security Patterns:**

| Pattern | Implementation | PDF Ref |
|---------|----------------|---------|
| **API Authentication** | JWT tokens with signature verification | 8.4.1 |
| **CSRF Protection** | CSRF tokens for state-changing operations | 8.4.2 |
| **Rate Limiting** | Per-user, per-IP limits (login: 5 attempts/15min) | 8.4.3 |
| **Input Validation** | Zod schemas at API boundary + DB constraints | 8.4.4 |
| **Output Encoding** | XSS prevention via React auto-escaping | 8.4.5 |
| **Secure Sessions** | HttpOnly cookies, SameSite, secure flag | 8.4.6 |
| **Secrets Management** | GCP Secret Manager (no hardcoded secrets) | 8.4.7 |

**Security Testing:**
- 🟢 MVP: Code review, dependency scan, basic OWASP ZAP
- 🔵 Production: Full penetration testing, compliance audit, regular vulnerability assessments

---

**Related Pages:**
- [Technical Requirements Overview](./00-overview.md)
- [Requirements](./02-requirements.md)
- [Infrastructure Architecture](./07-infrastructure-architecture.md)
- [Data Architecture](./06-data-architecture.md)
