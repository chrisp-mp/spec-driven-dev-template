---
# Jira/Confluence Metadata
confluence:
  space: HSBCREQ
  parent: Functional Requirements
  labels: [requirement, functional, integration, api]

jira:
  project: HSBC
  issue_type: Story
  components: [Requirements, Integration]
  labels: [requirement, integration, api]
  custom_fields:
    deliverable: "D1.5"
    work_package: "WP3"

# Document Metadata
title: "Requirement: System Integrations"
status: approved
version: 2.0
author: Integration Team
created: 2025-09-15
last_updated: 2025-10-07
reviewers: [Technical Lead, Integration Architect, Product Manager, Security Officer]
related_docs:
  - specifications/architecture/system-overview
  - specifications/features/mandate-onboarding-dashboard
  - specifications/features/kpi-management-dashboard
  - specifications/features/client-reporting
---

# Requirement: System Integrations

## Executive Summary

The HSBC Client Portal must integrate with multiple existing HSBC systems to provide a unified experience. Key integrations include Appian (workflow management), Clearwater (analytics), IBM BPM (document workflows), Qlik Sense (BI), MS Dynamics CRM (client data), and FactSet (market data). All integrations must be secure, reliable, and performant to deliver real-time or near-real-time data to portal users.

**Priority:** Critical
**Status:** Approved
**Target Delivery:** Q4 2025 (MVP)

---

## Problem Statement

### Current Situation

HSBC Asset Management uses multiple disconnected systems, each serving specific functions:

**Core Systems:**
- **Appian** - Mandate onboarding workflows
- **IBM BPM** - Document management workflows
- **Clearwater** - Portfolio analytics and reporting
- **Qlik Sense** - Business intelligence dashboards
- **MS Dynamics CRM** - Client relationship management
- **FactSet** - Market data and benchmarks

**Integration Challenges:**
- **No Data Flow:** Systems don't communicate, requiring manual data entry
- **Data Silos:** Same data duplicated across systems with inconsistencies
- **Manual Processes:** Users manually move data between systems
- **Limited Visibility:** Cannot see holistic view across systems
- **Integration Complexity:** Point-to-point integrations are brittle and hard to maintain

**Key Pain Points:**
- **Data Entry Duplication:** Users enter same client data in 3-4 different systems
- **Data Inconsistency:** Client name differs across systems, causing confusion
- **Workflow Breaks:** Manual handoffs between systems cause delays
- **No Real-Time Updates:** Changes in one system not reflected in others
- **High Maintenance Cost:** Each integration maintained separately

### Desired Outcome

An integration architecture that provides:

**Unified Data Access:**
- Portal as single point of access to all system data
- Real-time or near-real-time data synchronization
- Consistent data models across sources
- API-first integration approach

**Reliable Integration:**
- Robust error handling and retry logic
- Fallback strategies for system unavailability
- Monitoring and alerting for integration health
- Comprehensive logging for debugging

**Secure Communication:**
- All integrations encrypted (TLS 1.2+)
- API key and OAuth 2.0 authentication
- Network-level security (VPN, private networking)
- Audit trail of all data access

**Performance:**
- Sub-second response times for real-time queries
- Efficient batch processing for bulk data
- Caching to reduce load on source systems
- Horizontal scaling for high throughput

**Expected Benefits:**
- **Elimination of Manual Entry:** 95% reduction in duplicate data entry
- **Data Consistency:** Single source of truth for all client data
- **Real-Time Visibility:** Current data available across all functions
- **Faster Workflows:** Automated data flow reduces cycle times by 30%
- **Lower Maintenance:** Centralized integration platform reduces overhead

### Business Impact

**If we solve this:**
- Save 5-10 hours per user per week (no duplicate entry)
- Eliminate data inconsistency errors (100+ per month)
- Enable real-time decision making
- Reduce system maintenance costs by 40%
- Foundation for future integrations

**If we don't solve this:**
- Continue wasting effort on manual data transfer
- Data quality issues persist and worsen
- Cannot deliver unified portal experience
- High technical debt and maintenance burden
- Limited ability to add new capabilities

---

## Stakeholders

### Primary Stakeholders

| Stakeholder | Role | Interest | Influence |
|-------------|------|----------|-----------|
| Integration Architect | Technical Lead | Integration reliability and maintainability | High |
| Operations Team | Daily Users | System availability and data accuracy | High |
| IT Security | Security | Secure data exchange and access controls | High |
| Appian Team | System Owner | Appian integration impact | Medium |
| Clearwater Team | System Owner | Clearwater integration impact | Medium |
| DevOps Team | Operations | Monitoring and incident response | Medium |

### End Users

**User Group 1: Portal Users (Indirect)**
- **Size:** 125 users
- **Impact:** Experience seamless access to integrated data
- **Expectation:** Fast, reliable, current data

**User Group 2: Integration Support Team**
- **Size:** 5 engineers
- **Frequency:** Daily monitoring, troubleshooting as needed
- **Technical Proficiency:** High
- **Key Needs:** Monitoring dashboards, log access, incident alerts

**User Group 3: System Administrators (Source Systems)**
- **Size:** 10-15 across all systems
- **Frequency:** Ad-hoc for integration issues
- **Technical Proficiency:** High
- **Key Needs:** API documentation, integration patterns, error logs

---

## User Personas

### Persona 1: Michael Zhang - Integration Architect

**Background:**
- **Demographics:** 40 years old, 12 years with HSBC IT
- **Experience:** Enterprise integration expert, API design
- **Goals:** Reliable, maintainable, scalable integrations

**Needs:**
- Well-documented APIs from source systems
- Standardized integration patterns
- Comprehensive monitoring and alerting
- Error handling and retry mechanisms
- Performance metrics and optimization

**Pain Points:**
- Inconsistent API designs across systems
- Poor error messages from source systems
- Limited visibility into integration health
- Difficult to troubleshoot production issues
- Manual work to maintain integrations

**Quote:** "I need standardized integration patterns and comprehensive monitoring. When something breaks at 2 AM, I need to know exactly what and why."

### Persona 2: Lisa Wang - Operations Engineer

**Background:**
- **Demographics:** 32 years old, 6 years with HSBC
- **Experience:** System operations, incident management
- **Goals:** 99.9% uptime, fast incident resolution

**Needs:**
- Real-time health monitoring
- Alerts before users notice issues
- Clear runbooks for common problems
- Quick access to logs and diagnostics
- Automated remediation where possible

**Pain Points:**
- Integration failures discovered by users
- Difficult to diagnose root cause quickly
- Manual intervention required for simple issues
- No visibility into data flow
- Cascading failures across systems

**Quote:** "I need to know about integration problems before users do, and I need tools to fix them quickly."

### Persona 3: Robert Chen - Appian System Administrator

**Background:**
- **Demographics:** 45 years old, 8 years managing Appian
- **Experience:** Appian expert, workflow design
- **Goals:** Maintain Appian performance and stability

**Needs:**
- Minimal impact on Appian from portal integration
- Clear API usage patterns
- Rate limiting to prevent overload
- Advance notice of integration changes
- Support for troubleshooting portal issues

**Pain Points:**
- Portal integration caused Appian slowdown in past
- Difficult to distinguish portal issues from Appian issues
- API changes break portal without notice
- Excessive API calls during development/testing

**Quote:** "Portal integration is important, but it can't impact Appian's performance for our other critical applications."

---

## Integration Requirements

### REQ-I-001: Appian Workflow Integration

**System:** AMG Appian
**Purpose:** Mandate onboarding workflow status and task management
**Priority:** Must Have

**Integration Requirements:**
- **Data Flow:** Bidirectional (read workflow status, update tasks)
- **Integration Method:** REST API + webhooks
- **Authentication:** API key + OAuth 2.0
- **Frequency:**
  - Webhooks: Real-time on workflow events
  - Polling: Every 15 minutes as fallback
  - On-demand: User-triggered refresh

**Data Requirements:**
- **From Appian:**
  - Workflow definitions and stages
  - Active workflow instances
  - Task details (name, status, assigned user, due date)
  - Workflow events (task completed, stage changed)
- **To Appian:**
  - Task status updates (complete, reject, reassign)
  - Task comments and attachments
  - Workflow start requests (future)

**Non-Functional Requirements:**
- **Response Time:** < 500ms for API calls (p95)
- **Throughput:** 100 requests per minute
- **Availability:** 99.9% uptime
- **Error Handling:** Retry with exponential backoff (3 attempts)
- **Fallback:** Show cached data with timestamp if unavailable

**Security Requirements:**
- TLS 1.2+ encryption
- API key rotation every 90 days
- Network access via HSBC VPN
- Rate limiting: 100 req/min per API key

**Acceptance Criteria:**
- [ ] Read all active workflows via API
- [ ] Receive webhook notifications for workflow events
- [ ] Update task status via API
- [ ] Handle Appian downtime gracefully
- [ ] Log all API interactions

---

### REQ-I-002: Clearwater Analytics Integration

**System:** Clearwater Analytics
**Purpose:** Portfolio performance, risk metrics, and reporting data
**Priority:** Must Have

**Integration Requirements:**
- **Data Flow:** Unidirectional (read-only from Clearwater)
- **Integration Method:**
  - Daily ETL: Batch data extract
  - API: Real-time queries for latest data
- **Authentication:** OAuth 2.0 with refresh tokens
- **Frequency:**
  - ETL: Daily at 6 AM HKT
  - API: On-demand for real-time queries
  - Cache: 1-hour TTL

**Data Requirements:**
- **From Clearwater:**
  - Portfolio holdings and positions
  - Performance metrics (returns, volatility, Sharpe ratio)
  - Risk metrics (VaR, tracking error, beta)
  - Attribution data (sector, asset class)
  - Benchmark data
  - Transaction history

**Non-Functional Requirements:**
- **ETL Duration:** < 30 minutes for full refresh
- **API Response Time:** < 2 seconds (p95)
- **Data Volume:** 500MB daily ETL, 10K API requests/day
- **Availability:** ETL failure allows T+2 data usage
- **Error Handling:** Log ETL failures, alert after 3 failures

**Security Requirements:**
- TLS 1.2+ encryption
- OAuth tokens refreshed every 30 minutes
- Data encrypted at rest in portal database
- Access logged for audit

**Acceptance Criteria:**
- [ ] Daily ETL extracts all required data
- [ ] API queries return latest data
- [ ] Data transformed to portal data model
- [ ] Cache reduces API load by 80%
- [ ] Handle Clearwater downtime with cached data

---

### REQ-I-003: IBM BPM Document Workflow Integration

**System:** IBM BPM
**Purpose:** Document approval workflows and status
**Priority:** Must Have

**Integration Requirements:**
- **Data Flow:** Bidirectional (trigger workflows, receive status)
- **Integration Method:** REST API + webhooks
- **Authentication:** API key
- **Frequency:**
  - Webhooks: Real-time on workflow events
  - API: On-demand for workflow actions

**Data Requirements:**
- **From IBM BPM:**
  - Document workflow status
  - Approval history
  - Task assignments
- **To IBM BPM:**
  - Document upload triggers workflow
  - Workflow action requests (approve, reject)

**Non-Functional Requirements:**
- **Response Time:** < 1 second for workflow trigger
- **Throughput:** 50 document uploads per hour
- **Availability:** 99.5% uptime
- **Error Handling:** Queue failed uploads for retry

**Security Requirements:**
- TLS 1.2+ encryption
- API key rotation every 90 days
- Document content encrypted in transit

**Acceptance Criteria:**
- [ ] Document upload triggers IBM BPM workflow
- [ ] Receive workflow status updates via webhook
- [ ] Handle IBM BPM downtime with queuing
- [ ] Log all workflow interactions

---

### REQ-I-004: Qlik Sense BI Integration

**System:** Qlik Sense
**Purpose:** Embedded analytics dashboards
**Priority:** Should Have

**Integration Requirements:**
- **Data Flow:** Unidirectional (embed Qlik dashboards)
- **Integration Method:** SSO + iframe embedding
- **Authentication:** Qlik SSO with SAML/JWT
- **Frequency:** Real-time user access

**Data Requirements:**
- **From Qlik:**
  - Dashboard views (embedded)
  - Dashboard metadata (available dashboards)

**Non-Functional Requirements:**
- **SSO Token Generation:** < 500ms
- **Dashboard Load Time:** < 5 seconds
- **Availability:** Graceful failure if Qlik unavailable
- **Error Handling:** Show message with link to Qlik directly

**Security Requirements:**
- SSO token expiry: 30 minutes
- HTTPS only for embedded content
- Content Security Policy (CSP) configured

**Acceptance Criteria:**
- [ ] Generate Qlik SSO token for authenticated users
- [ ] Embed Qlik dashboards in portal iframe
- [ ] Handle Qlik downtime with direct link fallback
- [ ] Track embedded dashboard usage

---

### REQ-I-005: MS Dynamics CRM Integration

**System:** Microsoft Dynamics CRM
**Purpose:** Client relationship and interaction data
**Priority:** Should Have

**Integration Requirements:**
- **Data Flow:** Unidirectional (read client data)
- **Integration Method:** Microsoft Dataverse API
- **Authentication:** OAuth 2.0 with Azure AD
- **Frequency:**
  - Batch sync: Daily at midnight
  - API: On-demand queries
  - Cache: 24-hour TTL

**Data Requirements:**
- **From CRM:**
  - Client contact information
  - Relationship history
  - Recent interactions
  - Account notes

**Non-Functional Requirements:**
- **API Response Time:** < 1 second (p95)
- **Batch Sync Duration:** < 15 minutes
- **Availability:** 99% uptime
- **Error Handling:** Use cached data if CRM unavailable

**Security Requirements:**
- OAuth 2.0 with refresh tokens
- TLS 1.2+ encryption
- Data minimization (only required fields)

**Acceptance Criteria:**
- [ ] Daily sync of client data
- [ ] Real-time client lookup via API
- [ ] Cache reduces CRM load
- [ ] Handle CRM downtime gracefully

---

### REQ-I-006: FactSet Market Data Integration

**System:** FactSet
**Purpose:** Benchmark indices and market data
**Priority:** Nice to Have

**Integration Requirements:**
- **Data Flow:** Unidirectional (read market data)
- **Integration Method:** FactSet API
- **Authentication:** API key
- **Frequency:**
  - Daily: End-of-day market data
  - Intraday: 15-minute delayed quotes

**Data Requirements:**
- **From FactSet:**
  - Benchmark index values
  - Index constituents
  - Market indicators

**Non-Functional Requirements:**
- **API Response Time:** < 2 seconds (p95)
- **Data Volume:** 100MB daily
- **Availability:** Use cached data if unavailable
- **Error Handling:** Retry with backoff

**Security Requirements:**
- TLS 1.2+ encryption
- API key rotation every 90 days
- Rate limiting per FactSet terms

**Acceptance Criteria:**
- [ ] Daily benchmark data refresh
- [ ] Cache reduces API calls
- [ ] Handle FactSet downtime
- [ ] Cost tracking for API usage

---

## Integration Architecture Requirements

### REQ-IA-001: API Gateway

**Requirement:** Centralized API gateway for all external integrations
**Priority:** Must Have

**Acceptance Criteria:**
- [ ] Kong API Gateway deployed
- [ ] All external API calls routed through gateway
- [ ] Request/response logging
- [ ] Rate limiting enforced
- [ ] API key management
- [ ] Monitoring and analytics

### REQ-IA-002: Integration Monitoring

**Requirement:** Comprehensive monitoring of all integrations
**Priority:** Must Have

**Acceptance Criteria:**
- [ ] Real-time health checks for each integration
- [ ] Dashboards showing integration status
- [ ] Alerts for failures (email, SMS, PagerDuty)
- [ ] SLA tracking per integration
- [ ] Performance metrics (latency, throughput)
- [ ] Error rate tracking

### REQ-IA-003: Error Handling and Retry Logic

**Requirement:** Robust error handling for all integrations
**Priority:** Must Have

**Acceptance Criteria:**
- [ ] Exponential backoff retry (max 3 attempts)
- [ ] Circuit breaker pattern for failing services
- [ ] Dead letter queues for failed messages
- [ ] Error logging with context
- [ ] Automated alerts on repeated failures

### REQ-IA-004: Caching Strategy

**Requirement:** Intelligent caching to reduce load on source systems
**Priority:** Must Have

**Acceptance Criteria:**
- [ ] Redis cache for frequently accessed data
- [ ] Configurable TTL per data type
- [ ] Cache invalidation on data updates
- [ ] Cache hit rate > 70%
- [ ] Cache warming for predictable access patterns

### REQ-IA-005: Data Transformation Layer

**Requirement:** Standardized data transformation across integrations
**Priority:** Must Have

**Acceptance Criteria:**
- [ ] Consistent data models in portal
- [ ] ETL pipelines for batch data
- [ ] Real-time transformation for API data
- [ ] Data quality validation
- [ ] Schema versioning

---

## Non-Functional Requirements

### Performance

**REQ-P-001: API Response Time**
- Real-time APIs: < 500ms (p95)
- Batch APIs: < 5 seconds (p95)
- Rationale: User experience

**REQ-P-002: Throughput**
- 1000 API requests per minute aggregate
- 100 concurrent API calls
- Rationale: Peak usage handling

**REQ-P-003: Data Freshness**
- Real-time data: < 5 minute lag
- Batch data: T+1 (next business day)
- Rationale: Decision-making needs

### Reliability

**REQ-R-001: Integration Availability**
- 99.5% uptime per integration
- Graceful degradation if source unavailable
- Rationale: Business continuity

**REQ-R-002: Data Consistency**
- Eventual consistency within 15 minutes
- Conflict resolution for simultaneous updates
- Rationale: Data integrity

### Security

**REQ-S-001: Encryption**
- TLS 1.2+ for all API calls
- Certificates managed by GCP Certificate Manager
- Rationale: Data protection

**REQ-S-002: Authentication**
- No credentials in code or configs
- Secrets stored in Secret Manager
- Token rotation automated
- Rationale: Security best practices

**REQ-S-003: Network Security**
- VPN or private networking for internal systems
- IP whitelisting where required
- Rate limiting per integration
- Rationale: Defense in depth

---

## Success Metrics

### Key Performance Indicators (KPIs)

**KPI 1: Integration Uptime**
- **Target:** 99.5% per integration
- **Measurement:** Uptime monitoring

**KPI 2: API Response Time**
- **Target:** < 500ms (p95)
- **Measurement:** APM tools

**KPI 3: Data Freshness**
- **Target:** < 5 min lag for real-time, T+1 for batch
- **Measurement:** Data timestamp tracking

**KPI 4: Error Rate**
- **Target:** < 0.1% for API calls
- **Measurement:** Error logging and alerting

**KPI 5: Cache Hit Rate**
- **Target:** > 70%
- **Measurement:** Cache analytics

---

## Risks and Mitigation

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| Source system API changes break integration | Medium | High | Versioned APIs, integration tests, change notifications |
| Performance degradation under load | Medium | Medium | Load testing, caching, circuit breakers |
| Data inconsistency across systems | Medium | High | Data validation, reconciliation jobs, alerting |
| Security vulnerabilities | Low | High | Security reviews, penetration testing, key rotation |
| Integration failures cascade | Low | High | Circuit breakers, fallback strategies, isolation |

---

## Approval and Sign-off

| Role | Name | Status | Date |
|------|------|--------|------|
| Integration Architect | Michael Zhang | Approved | 2025-09-20 |
| Security Officer | James Liu | Approved | 2025-09-18 |
| Technical Lead | David Kim | Approved | 2025-09-19 |
| Product Manager | Lisa Tan | Approved | 2025-09-20 |

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-09-15 | Integration Team | Initial draft |
| 2.0 | 2025-10-07 | Integration Team | Final approved version |
