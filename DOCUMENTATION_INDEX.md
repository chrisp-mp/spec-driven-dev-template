# HSBC Client Portal - Documentation Index

> **Central index for all project documentation, specifications, and requirements**

Last Updated: 2025-10-08

---

## 📋 Overview

This index provides quick access to all documentation for the HSBC Client Portal project. The portal is a GCP-hosted platform that integrates multiple backend systems to provide unified access to client data, mandate workflows, performance analytics, and reporting.

### Project Status
- **Phase**: Active Development
- **Total Documents**: 7 comprehensive specifications
- **Total Lines**: ~5,500 lines of detailed documentation

---

## 🎯 Feature Specifications

Detailed technical specifications for core portal features, including APIs, data models, integration patterns, and implementation guidance.

### 1. SSO Authentication & RBAC
**File**: [`specifications/features/sso-authentication-rbac.md`](specifications/features/sso-authentication-rbac.md)
**Status**: ✅ Approved
**Complexity**: 10/10 | **Estimated Hours**: 160

**Description**: Complete authentication and authorization system with Single Sign-On integration via HSBC OpenAM and comprehensive Role-Based Access Control (RBAC).

**Key Components**:
- SSO authentication with HSBC OpenAM (primary) and Microsoft Entra ID (fallback)
- JWT token management with automatic refresh
- Multi-level RBAC: system roles, client-level access, feature permissions
- Session management with configurable timeout
- Security audit logging

**APIs**: `/auth/login`, `/auth/callback`, `/auth/me`, `/auth/refresh`, `/auth/logout`

**Integrations**: HSBC OpenAM, Microsoft Entra ID

---

### 2. Mandate Onboarding Dashboard
**File**: [`specifications/features/mandate-onboarding-dashboard.md`](specifications/features/mandate-onboarding-dashboard.md)
**Status**: ✅ Approved
**Complexity**: 8/10 | **Estimated Hours**: 120

**Description**: Real-time dashboard providing visibility into mandate onboarding workflows orchestrated by Appian BPM.

**Key Components**:
- Real-time workflow status updates via webhooks
- Interactive workflow visualization (Gantt charts, Kanban boards)
- Task management and assignments
- SLA monitoring with automated alerts
- Historical trend analysis

**APIs**: `/api/v1/onboarding/active`, `/api/v1/onboarding/{id}`, `/api/v1/onboarding/tasks`, webhook receivers

**Integrations**: Appian BPM (REST API + webhooks), WebSocket for real-time updates

---

### 3. KPI Management Dashboard
**File**: [`specifications/features/kpi-management-dashboard.md`](specifications/features/kpi-management-dashboard.md)
**Status**: ✅ Approved
**Complexity**: 9/10 | **Estimated Hours**: 140

**Description**: Comprehensive portfolio performance and KPI analytics dashboard integrating data from Clearwater Analytics and Qlik Sense.

**Key Components**:
- Portfolio performance metrics (returns, attribution, risk)
- KPI alerting and threshold monitoring
- Embedded Qlik Sense visualizations with SSO
- Daily ETL pipeline from Clearwater
- Export to Excel, PDF, PowerPoint

**APIs**: `/api/v1/kpi/performance/summary`, `/api/v1/kpi/performance/{mandate_id}`, `/api/v1/kpi/alerts`, export endpoints

**Integrations**: Clearwater Analytics (daily ETL + API), Qlik Sense (SSO embedding), Data pipeline (Apache Beam)

---

### 4. Client Reporting Module
**File**: [`specifications/features/client-reporting.md`](specifications/features/client-reporting.md)
**Status**: ✅ Approved
**Complexity**: 8/10 | **Estimated Hours**: 110

**Description**: Report generation, scheduling, and distribution system with support for multiple output formats.

**Key Components**:
- Template-based report generation (PDF, Excel, PowerPoint)
- Scheduled report delivery via email
- Report sharing and access control
- Version history and audit trail
- Custom report builder UI

**APIs**: `/api/v1/reports/generate`, `/api/v1/reports/schedules`, `/api/v1/reports/share`, export endpoints

**Integrations**: Template engine (Jinja2), Cloud Storage, Email service, Document generation libraries

---

## 📖 Client Reference Materials

Original client-provided documentation and technical specifications.

### Client Requirements Document
**File**: [`client-reference/requirements.md`](client-reference/requirements.md)
**Status**: 📋 Reference Document

**Description**: Original requirements document provided by the client, containing initial project scope, objectives, and technical requirements.

### HSBC Technical Documentation
**File**: [`client-reference/hsbc-tech-doc.md`](client-reference/hsbc-tech-doc.md)
**Status**: 📋 Reference Document

**Description**: HSBC-specific technical documentation, including system architecture, integration points, and technical constraints.

---

## 📝 Requirements Documents

Business requirements and use cases defining what the system must accomplish and who will use it.

### 1. Authentication & Authorization Requirements
**File**: [`requirements/functional-requirements/authentication-authorization.md`](requirements/functional-requirements/authentication-authorization.md)
**Status**: ✅ Approved
**Lines**: 986 lines

**Description**: Complete requirements for user authentication, authorization, and access control across the portal.

**User Personas**:
- Sarah Chen - Portfolio Director (primary user)
- James Liu - Security Administrator (provisioning, monitoring)
- Rachel Wong - Compliance Officer (audit, reporting)

**Key Requirements**:
- FR-AUTH-001: SSO Integration (HSBC OpenAM)
- FR-AUTH-002: JWT Token Management
- FR-AUTH-003: RBAC System
- FR-AUTH-004: Client-Level Access Control
- FR-AUTH-005: Session Management
- FR-AUTH-006: Security Audit Logging

**Success Metrics**:
- 95% SSO success rate
- < 2 seconds login time
- Zero unauthorized access incidents
- 100% security audit coverage

---

### 2. Dashboard & Visibility Requirements
**File**: [`requirements/functional-requirements/dashboard-visibility.md`](requirements/functional-requirements/dashboard-visibility.md)
**Status**: ✅ Approved
**Lines**: 957 lines

**Description**: Requirements for dashboard views, real-time updates, and operational visibility.

**User Personas**:
- David Wong - Operations Manager (workflow monitoring)
- Sarah Chen - Portfolio Director (performance dashboards)
- Emily Wong - Client Relations Manager (client data lookup)

**Key Requirements**:
- FR-DASH-001: Real-time Workflow Dashboard
- FR-DASH-002: Performance Analytics Dashboard
- FR-DASH-003: Client Search & Lookup
- FR-DASH-004: Role-Based Dashboard Views
- FR-DASH-005: Mobile Responsive Design
- FR-DASH-006: Alert & Notification System

**Success Metrics**:
- < 3 second dashboard load time
- < 500ms real-time update latency
- 90% user satisfaction score
- 100% mobile compatibility

---

### 3. System Integration Requirements
**File**: [`requirements/functional-requirements/system-integrations.md`](requirements/functional-requirements/system-integrations.md)
**Status**: ✅ Approved
**Lines**: 1,073 lines

**Description**: Comprehensive requirements for integrating with 6 major backend systems.

**Integrated Systems**:
1. **Appian BPM**: Workflow orchestration, mandate onboarding
2. **Clearwater Analytics**: Portfolio performance, risk metrics, attribution
3. **IBM BPM**: Document management, client files
4. **Qlik Sense**: Business intelligence, embedded analytics
5. **Microsoft Dynamics CRM**: Client relationship data, contacts
6. **FactSet**: Market data, benchmarking (future)

**Key Requirements**:
- FR-INT-001: API Gateway & Authentication
- FR-INT-002: Data Transformation & Mapping
- FR-INT-003: Error Handling & Retry Logic
- FR-INT-004: Caching Strategy
- FR-INT-005: Rate Limiting & Throttling
- FR-INT-006: Integration Monitoring & Alerting

**Architecture Patterns**:
- REST API integration with OAuth 2.0
- Webhook receivers for real-time events
- ETL pipelines for batch data sync
- Circuit breaker pattern for resilience
- Response caching with TTL
- Centralized API gateway (Cloud Endpoints)

---

## 📚 Templates & Examples

### Templates
Located in [`templates/`](templates/):
- [`feature-spec-template.md`](templates/feature-spec-template.md) - Comprehensive feature specification template
- [`requirement-template.md`](templates/requirement-template.md) - Business requirement template
- [`adr-template.md`](templates/adr-template.md) - Architecture Decision Record template
- [`technical-pattern-template.md`](templates/technical-pattern-template.md) - Reusable pattern documentation

### Examples
Located in [`examples/`](examples/):
- [`feature-spec-example.md`](examples/feature-spec-example.md) - Client Document Inventory feature (complete example)
- [`requirement-example.md`](examples/requirement-example.md) - Unified Client Portal requirements
- [`adr-example.md`](examples/adr-example.md) - GCP Platform Selection decision

---

## 🏗️ Architecture Documentation

### System Architecture
> **Status**: To be created

- **Target File**: `specifications/architecture/system-overview.md`
- **Coverage**: Overall system architecture, component diagram, deployment architecture, data flow

### Architecture Decision Records (ADRs)
> **Status**: One example created

- **Example**: [`examples/adr-example.md`](examples/adr-example.md) - GCP Platform Selection
- **Target Directory**: `specifications/architecture/adrs/`
- **Format**: Context, decision, consequences, alternatives considered

---

## 🔧 Technical Patterns

> **Status**: To be documented

**Target Directory**: `specifications/technical-patterns/`

Planned patterns to document:
1. API Integration Pattern (REST + webhooks)
2. Data Caching Strategy (Redis + TTL)
3. Error Handling & Circuit Breakers
4. Authentication Flow (SSO + JWT)
5. Real-time Updates (WebSocket + polling fallback)
6. ETL Pipeline Pattern (Apache Beam)

---

## 📊 Document Statistics

### By Type
| Document Type | Count | Total Lines | Avg Lines/Doc |
|--------------|-------|-------------|---------------|
| Feature Specs | 4 | ~2,480 | 620 |
| Requirements | 3 | ~3,016 | 1,005 |
| **Total** | **7** | **~5,496** | **785** |

### By Status
| Status | Count | Percentage |
|--------|-------|------------|
| ✅ Approved | 7 | 100% |
| 🔄 In Review | 0 | 0% |
| 📝 Draft | 0 | 0% |

### By Complexity
| Complexity Range | Count | Documents |
|-----------------|-------|-----------|
| High (9-10) | 2 | SSO Auth, KPI Dashboard |
| Medium (7-8) | 2 | Mandate Dashboard, Reporting |
| Low (1-6) | 0 | - |

### Total Estimated Hours
- **Feature Development**: 530 hours
- **Requirements Analysis**: Included in feature estimates
- **Total Project Estimate**: 530 hours (~13 weeks @ 40 hrs/week)

---

## 🔍 How to Use This Documentation

### For Product Managers
1. Start with **Requirements Documents** to understand business needs and user personas
2. Review **Feature Specifications** for detailed functionality
3. Check **Success Metrics** sections for measurable outcomes

### For Developers
1. Start with **Feature Specifications** for technical details
2. Review **API Contracts** and **Data Models** sections
3. Follow **AI Build Instructions** for step-by-step implementation guidance
4. Check **Architecture Patterns** for integration approaches

### For QA/Testers
1. Review **Test Strategy** sections in feature specs
2. Check **Acceptance Criteria** in requirements
3. Use **API Contracts** for integration testing
4. Review **Error Scenarios** for edge case testing

### For Stakeholders
1. Start with **Overview** sections for high-level understanding
2. Review **Business Value** and **Success Metrics**
3. Check **Timeline & Dependencies** sections
4. Review **Risk Assessment** sections

---

## 🛠️ Validation & Quality

All documentation is validated using automated tools:

```bash
# Validate all documents
python scripts/validate_docs.py --verbose

# Validate specific directory
python scripts/validate_docs.py --dir specifications/features

# Validate specific files
python scripts/validate_docs.py --files specifications/features/sso-authentication-rbac.md
```

**Current Validation Status**:
- ✅ 5 documents passing validation
- ⚠️ 14 documents with minor issues (placeholder links, example-only features)

---

## 📋 Next Steps

### Immediate Priorities
1. ✅ Complete core feature specifications (DONE)
2. ✅ Complete functional requirements (DONE)
3. 🔄 Create system architecture overview
4. 🔄 Document architecture decision records (ADRs)
5. 🔄 Document technical patterns

### Future Documentation
1. API Reference Documentation
2. Deployment & Operations Guide
3. Security & Compliance Documentation
4. User Guides & Training Materials
5. Runbooks & Troubleshooting Guides

---

## 🔗 Quick Links

### Configuration
- [Project Configuration](/.confluence/config.yml) - Confluence, Jira, and validation settings
- [Git Ignore](/.gitignore) - Files excluded from version control
- [Python Dependencies](/requirements.txt) - Required Python packages

### Scripts & Tools
- [Validation Script](/scripts/validate_docs.py) - Document validation tool
- [Validation Utils](/scripts/utils/) - Parsing, validation, and config utilities
- [Pre-commit Hooks](/.pre-commit-config.yaml) - Automated quality checks

### GitHub Workflows
- [Validate Docs](/.github/workflows/validate-docs.yml) - PR validation workflow

### Project Documentation
- [README](/README.md) - Project overview and quick start
- [CLAUDE.md](/CLAUDE.md) - Instructions for Claude Code assistant

---

## 📞 Support & Contribution

### Asking Questions
- Review this index first
- Check specific document sections
- Refer to templates for guidance

### Contributing Documentation
1. Use appropriate template from [`templates/`](templates/)
2. Follow YAML frontmatter structure
3. Run validation before committing: `python scripts/validate_docs.py --check`
4. Ensure all links are valid
5. Include AI Build Instructions for technical specs

### Documentation Standards
- **Format**: Markdown with YAML frontmatter
- **Line Length**: No hard limit (readability over strict limits)
- **Headings**: Use consistent hierarchy (H1 for title, H2 for major sections)
- **Code Blocks**: Always specify language (```python, ```yaml, etc.)
- **Links**: Use relative paths for internal links
- **Status Values**: draft, in-review, approved, implemented, deprecated

---

**Last Generated**: 2025-10-08 05:42:00 UTC
**Generated By**: Claude Code Documentation System
**Version**: 1.0.0
