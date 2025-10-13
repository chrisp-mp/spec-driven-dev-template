---
# Jira/Confluence Metadata
confluence:
  space: HSBCSPEC
  parent: Feature Specifications
  labels: [feature-spec, mvp, reporting, documents]

jira:
  project: HSBC
  issue_type: Epic
  components: [Backend, Frontend, Integration]
  labels: [feature, mvp, reporting]
  custom_fields:
    deliverable: "D1.4"
    work_package: "WP2"
    complexity: 8
    estimated_hours: 110

# Document Metadata
title: "Feature: Client Reporting Module"
status: approved
version: 1.0
author: Product Team
created: 2025-09-24
last_updated: 2025-10-07
reviewers: [Product Manager, Technical Lead, Client Services Lead]
related_docs:
  - specifications/architecture/system-overview
  - requirements/functional-requirements/client-reporting
  - specifications/features/client-document-inventory
  - specifications/features/kpi-management-dashboard
---

# Feature: Client Reporting Module

## Overview

A comprehensive module for generating, managing, and distributing standardized and ad-hoc client reports. The module integrates with Clearwater for data sourcing, provides customizable templates, supports scheduled generation, and enables secure distribution to clients via the portal or email.

**Status:** Approved
**Target Release:** MVP Phase 1
**Priority:** High

---

## Business Context

### Problem Statement

Client reporting is currently a manual, time-consuming process:
- **Manual Report Creation:** Analysts spend 4-6 hours per week manually compiling data from multiple sources
- **Inconsistent Formats:** Different analysts use different templates, causing client confusion
- **Distribution Delays:** Reports emailed individually, often with delays
- **Version Control Issues:** Multiple versions of reports circulating, unclear which is current
- **Limited Self-Service:** Clients must wait for scheduled reports, cannot access on-demand
- **Audit Trail Gaps:** Difficult to track who accessed which reports and when

This creates client dissatisfaction, operational inefficiency, and compliance risks.

### User Stories

- **As a** Client Servicing Representative
  **I want to** generate standard client reports with one click
  **So that** I can respond quickly to client requests

- **As a** Portfolio Director
  **I want to** schedule monthly performance reports to generate automatically
  **So that** clients receive timely updates without manual work

- **As a** Client
  **I want to** access my latest reports through the portal anytime
  **So that** I don't have to wait for scheduled distributions

- **As a** Compliance Officer
  **I want to** track all report generation and distribution
  **So that** we have a complete audit trail for regulatory reviews

### Success Metrics

- **Report Generation Time:** < 2 minutes for standard reports (down from 30+ minutes manual)
- **User Adoption:** 90% of client reports generated through portal
- **Client Self-Service:** 50% of report views by clients directly in portal
- **Time Savings:** 4 hours saved per analyst per week
- **Distribution Speed:** Reports available to clients within 1 hour of data refresh

### Acceptance Criteria

- [ ] Generate standardized reports (performance, holdings, transactions)
- [ ] Integration with Clearwater for data
- [ ] Customizable report templates
- [ ] Scheduled report generation (monthly, quarterly, annual)
- [ ] Ad-hoc report generation on-demand
- [ ] Multiple output formats (PDF, Excel, PowerPoint)
- [ ] Secure client access via portal
- [ ] Email distribution with secure links
- [ ] Report version management
- [ ] Complete audit trail of generation and access

---

## Technical Specification

### System Architecture

**Components Involved:**
- **Frontend (React)** - Report builder UI, report viewer, scheduling interface
- **Report Service (Cloud Run)** - Report generation engine, template management
- **Clearwater Integration (Cloud Run)** - Data extraction and aggregation
- **Template Engine** - Report template rendering (Jinja2 or similar)
- **PDF Service** - PDF generation (WeasyPrint or Puppeteer)
- **Excel Service** - Excel generation (OpenPyXL)
- **Storage (Cloud Storage)** - Report storage with signed URLs
- **Database (CloudSQL)** - Report metadata, schedules, access logs
- **Scheduler (Cloud Scheduler)** - Automated report generation
- **Notification Service (Pub/Sub)** - Email notifications

**Integration Points:**
- Clearwater - Source data for reports
- Email Service (SendGrid) - Report distribution
- Document Inventory - Report storage and retrieval

**Data Flow:**
```
Scheduled Report:
  ↓
Cloud Scheduler → Trigger Report Job
  ↓
Report Service → Fetch Data from Clearwater
  ↓
Template Engine → Render Report
  ↓
PDF/Excel Service → Generate Output
  ↓
Cloud Storage → Store Report
  ↓
Database → Save Metadata
  ↓
Email Service → Send Notification
  ↓
Client → Access via Portal or Email Link

Ad-hoc Report:
  ↓
User Request → Report Service
  ↓
Real-time Generation → Storage → Return to User
```

### Data Model

#### Entities

**Entity Name:** `Report`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| report_id | UUID | Yes | Primary key | Unique |
| report_type | Enum | Yes | Type of report | performance, holdings, transactions, custom |
| template_id | UUID | Yes | Foreign key to ReportTemplate | Valid template |
| client_id | UUID | Yes | Foreign key to Client | Valid client |
| mandate_id | UUID | No | Foreign key to Mandate | Valid mandate if provided |
| report_name | String | Yes | Report display name | Max 255 chars |
| period_start | Date | Yes | Reporting period start | Not in future |
| period_end | Date | Yes | Reporting period end | After start date |
| file_format | Enum | Yes | Output format | pdf, excel, powerpoint |
| file_path | String | Yes | Cloud Storage path | Valid GCS URL |
| file_size | Integer | Yes | File size in bytes | Positive |
| status | Enum | Yes | Generation status | pending, generating, completed, failed |
| generated_by | UUID | Yes | User who generated | Valid user or system |
| generated_at | Timestamp | Yes | Generation time | Auto-generated |
| expires_at | Timestamp | No | Report expiration | Auto-delete after |
| is_scheduled | Boolean | Yes | Scheduled vs ad-hoc | true/false |
| schedule_id | UUID | No | Foreign key to ReportSchedule | If scheduled |
| error_message | Text | No | Error if failed | Max 2000 chars |
| created_at | Timestamp | Yes | Record creation | Auto-generated |

**Entity Name:** `ReportTemplate`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| template_id | UUID | Yes | Primary key | Unique |
| template_name | String | Yes | Template name | Max 255 chars |
| template_type | Enum | Yes | Report type | performance, holdings, transactions, custom |
| description | Text | No | Template description | Max 1000 chars |
| template_file | String | Yes | Template file path | Valid path |
| supported_formats | Array | Yes | Output formats | pdf, excel, powerpoint |
| required_data_fields | JSONB | Yes | Required data fields | Valid JSON |
| default_parameters | JSONB | No | Default parameters | Valid JSON |
| is_active | Boolean | Yes | Template active | true/false |
| created_by | UUID | Yes | Template creator | Valid user |
| created_at | Timestamp | Yes | Creation time | Auto-generated |
| updated_at | Timestamp | Yes | Last update | Auto-updated |

**Entity Name:** `ReportSchedule`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| schedule_id | UUID | Yes | Primary key | Unique |
| schedule_name | String | Yes | Schedule name | Max 255 chars |
| template_id | UUID | Yes | Foreign key to ReportTemplate | Valid template |
| client_id | UUID | Yes | Foreign key to Client | Valid client |
| mandate_id | UUID | No | Foreign key to Mandate | Valid mandate if provided |
| frequency | Enum | Yes | Generation frequency | daily, weekly, monthly, quarterly, annual |
| day_of_month | Integer | No | For monthly/quarterly | 1-31 |
| day_of_week | Integer | No | For weekly | 0-6 (Mon-Sun) |
| time_of_day | Time | Yes | Generation time (HKT) | Valid time |
| file_format | Enum | Yes | Output format | pdf, excel, powerpoint |
| distribution_list | JSONB | Yes | Email recipients | Valid JSON array |
| is_active | Boolean | Yes | Schedule active | true/false |
| last_run | Timestamp | No | Last generation | Auto-updated |
| next_run | Timestamp | Yes | Next scheduled run | Computed |
| created_by | UUID | Yes | Schedule creator | Valid user |
| created_at | Timestamp | Yes | Creation time | Auto-generated |
| updated_at | Timestamp | Yes | Last update | Auto-updated |

**Entity Name:** `ReportAccess`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| access_id | UUID | Yes | Primary key | Unique |
| report_id | UUID | Yes | Foreign key to Report | Valid report |
| user_id | UUID | No | User who accessed | Valid user or null (client) |
| client_email | String | No | Client email if external | Valid email |
| access_type | Enum | Yes | Type of access | view, download, email_open |
| ip_address | String | Yes | Client IP | Valid IP |
| user_agent | String | Yes | Browser info | Max 500 chars |
| timestamp | Timestamp | Yes | Access time | Auto-generated |

#### Relationships

- `Report` belongs to `ReportTemplate` (many-to-one)
- `Report` belongs to `Client` (many-to-one)
- `Report` may belong to `Mandate` (many-to-one, optional)
- `Report` may belong to `ReportSchedule` (many-to-one, optional)
- `Report` has many `ReportAccess` (one-to-many)
- `ReportSchedule` belongs to `ReportTemplate` (many-to-one)
- `ReportSchedule` belongs to `Client` (many-to-one)

### API Contracts

#### Endpoint 1: Generate Ad-hoc Report

**Method:** `POST`
**Path:** `/api/v1/reports/generate`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[operations, admin]` + client access check

**Request Body:**
```json
{
  "template_id": "template-uuid",
  "client_id": "client-uuid",
  "mandate_id": "mandate-uuid",
  "period_start": "2025-07-01",
  "period_end": "2025-09-30",
  "file_format": "pdf",
  "parameters": {
    "include_attribution": true,
    "include_charts": true,
    "language": "en"
  }
}
```

**Response (202 Accepted):**
```json
{
  "report_id": "report-uuid",
  "status": "generating",
  "estimated_completion": "2025-10-07T12:05:00Z",
  "status_url": "/api/v1/reports/report-uuid/status"
}
```

**Status Check Response (200 OK):**
```json
{
  "report_id": "report-uuid",
  "status": "completed",
  "report_name": "Q3 2025 Performance Report - HSBC Life Fund A",
  "file_format": "pdf",
  "file_size": 2457600,
  "generated_at": "2025-10-07T12:03:45Z",
  "download_url": "/api/v1/reports/report-uuid/download",
  "expires_at": "2025-10-14T12:03:45Z"
}
```

**Error Responses:**
- `400 Bad Request` - Invalid report parameters
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - User lacks access to client/mandate
- `500 Internal Server Error` - Report generation failed

#### Endpoint 2: List Reports

**Method:** `GET`
**Path:** `/api/v1/reports`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[viewer, approver, operations, admin]` + client access check

**Query Parameters:**
```
client_id: "uuid" (filter by client)
mandate_id: "uuid" (filter by mandate)
report_type: "performance" (filter by type)
period_start: "2025-01-01" (reports after this date)
period_end: "2025-12-31" (reports before this date)
status: "completed" (filter by status)
page: 1
page_size: 20
sort_by: "generated_at"
sort_order: "desc"
```

**Response (200 OK):**
```json
{
  "total": 156,
  "page": 1,
  "page_size": 20,
  "results": [
    {
      "report_id": "report-uuid",
      "report_type": "performance",
      "report_name": "Q3 2025 Performance Report",
      "client_id": "client-uuid",
      "client_name": "HSBC Life Fund A",
      "mandate_name": "General Investment Account",
      "period_start": "2025-07-01",
      "period_end": "2025-09-30",
      "file_format": "pdf",
      "file_size": 2457600,
      "status": "completed",
      "generated_by": "John Doe",
      "generated_at": "2025-10-01T09:00:00Z",
      "is_scheduled": true,
      "download_url": "/api/v1/reports/report-uuid/download"
    }
  ]
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - User lacks access to clients
- `500 Internal Server Error` - Query failed

#### Endpoint 3: Download Report

**Method:** `GET`
**Path:** `/api/v1/reports/{report_id}/download`
**Authentication:** Required (JWT or signed URL token)
**Authorization:** Role-based + client access OR valid signed URL

**Path Parameters:**
```
report_id: "report-uuid"
```

**Query Parameters (for signed URLs):**
```
token: "signed-url-token" (optional - for client access)
```

**Response (200 OK):**
```
Content-Type: application/pdf (or application/vnd.ms-excel, etc.)
Content-Disposition: attachment; filename="Q3_2025_Performance_Report.pdf"
Content-Length: 2457600

[Binary file data]
```

**Error Responses:**
- `401 Unauthorized` - Invalid or expired token
- `403 Forbidden` - User lacks access to this report
- `404 Not Found` - Report not found or expired
- `410 Gone` - Report deleted or expired
- `500 Internal Server Error` - Download failed

#### Endpoint 4: Create Report Schedule

**Method:** `POST`
**Path:** `/api/v1/reports/schedules`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[operations, admin]`

**Request Body:**
```json
{
  "schedule_name": "Monthly Performance Report - HSBC Life Fund A",
  "template_id": "template-uuid",
  "client_id": "client-uuid",
  "mandate_id": "mandate-uuid",
  "frequency": "monthly",
  "day_of_month": 5,
  "time_of_day": "09:00:00",
  "file_format": "pdf",
  "distribution_list": [
    "client@company.com",
    "relationship.manager@hsbc.com"
  ],
  "parameters": {
    "include_attribution": true,
    "language": "en"
  }
}
```

**Response (201 Created):**
```json
{
  "schedule_id": "schedule-uuid",
  "schedule_name": "Monthly Performance Report - HSBC Life Fund A",
  "template_name": "Standard Performance Report",
  "client_name": "HSBC Life Fund A",
  "frequency": "monthly",
  "day_of_month": 5,
  "time_of_day": "09:00:00",
  "file_format": "pdf",
  "distribution_list": ["client@company.com", "relationship.manager@hsbc.com"],
  "is_active": true,
  "next_run": "2025-11-05T09:00:00Z",
  "created_at": "2025-10-07T12:00:00Z"
}
```

**Error Responses:**
- `400 Bad Request` - Invalid schedule parameters
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - Insufficient permissions
- `500 Internal Server Error` - Schedule creation failed

#### Endpoint 5: Share Report via Email

**Method:** `POST`
**Path:** `/api/v1/reports/{report_id}/share`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[operations, admin]` + client access check

**Path Parameters:**
```
report_id: "report-uuid"
```

**Request Body:**
```json
{
  "recipients": [
    "client@company.com",
    "stakeholder@company.com"
  ],
  "message": "Please find attached the Q3 2025 performance report.",
  "expiry_days": 7,
  "allow_download": true
}
```

**Response (200 OK):**
```json
{
  "shared": true,
  "recipients": ["client@company.com", "stakeholder@company.com"],
  "share_links": {
    "client@company.com": "https://portal.hsbc.com/reports/view?token=abc123",
    "stakeholder@company.com": "https://portal.hsbc.com/reports/view?token=def456"
  },
  "expires_at": "2025-10-14T12:00:00Z",
  "emails_sent": 2
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - User lacks access to report
- `404 Not Found` - Report not found
- `500 Internal Server Error` - Email send failed

#### Endpoint 6: Get Available Templates

**Method:** `GET`
**Path:** `/api/v1/reports/templates`
**Authentication:** Required (JWT)
**Authorization:** Any authenticated user

**Query Parameters:**
```
report_type: "performance" (filter by type)
active_only: true (only active templates)
```

**Response (200 OK):**
```json
{
  "total": 8,
  "templates": [
    {
      "template_id": "template-uuid-1",
      "template_name": "Standard Performance Report",
      "template_type": "performance",
      "description": "Comprehensive quarterly performance report with attribution",
      "supported_formats": ["pdf", "excel"],
      "required_data_fields": ["returns", "holdings", "attribution"],
      "is_active": true
    },
    {
      "template_id": "template-uuid-2",
      "template_name": "Executive Summary",
      "template_type": "performance",
      "description": "Condensed one-page performance overview",
      "supported_formats": ["pdf", "powerpoint"],
      "required_data_fields": ["returns", "key_metrics"],
      "is_active": true
    }
  ]
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid token
- `500 Internal Server Error` - Query failed

### Frontend Components

#### Component 1: ReportGenerator

**Purpose:** UI for generating ad-hoc reports
**Location:** `src/pages/ReportGenerator.tsx`

**Props:** None

**State:**
- `selectedTemplate` - Selected report template
- `selectedClient` - Selected client
- `selectedMandate` - Selected mandate
- `periodStart` - Reporting period start
- `periodEnd` - Reporting period end
- `format` - Output format
- `parameters` - Report parameters
- `generating` - Generation in progress

**User Flow:**
1. User navigates to Report Generator
2. User selects report template from dropdown
3. User selects client and mandate
4. User sets reporting period
5. User chooses output format (PDF, Excel, PowerPoint)
6. User configures optional parameters
7. User clicks "Generate Report"
8. Progress indicator shows generation status
9. On completion, download link appears
10. User can share report via email

#### Component 2: ReportLibrary

**Purpose:** Browse and access historical reports
**Location:** `src/pages/ReportLibrary.tsx`

**Props:** None

**State:**
- `reports` - List of reports
- `filters` - Active filters
- `loading` - Loading state
- `selectedReport` - Currently selected for preview

**Features:**
- Grid or list view of reports
- Filter by client, mandate, type, date range
- Search by report name
- Sort by date, name, type
- Preview report in modal
- Download report
- Share report via email

#### Component 3: ReportScheduler

**Purpose:** Manage scheduled report generation
**Location:** `src/pages/ReportScheduler.tsx`

**Props:** None

**State:**
- `schedules` - List of schedules
- `showCreateModal` - Create schedule modal
- `editingSchedule` - Schedule being edited

**Features:**
- List all active schedules
- Create new schedule
- Edit existing schedule
- Enable/disable schedule
- View schedule history
- Test schedule (generate now)

#### Component 4: ReportPreview

**Purpose:** In-browser report viewer
**Location:** `src/components/reports/ReportPreview.tsx`

**Props:**
- `reportId` (string) - Report ID
- `onClose` (function) - Close handler

**Features:**
- PDF viewer for PDF reports
- Table view for Excel reports
- Slide viewer for PowerPoint
- Download button
- Share button
- Print button
- Full-screen mode

#### Component 5: ReportShareModal

**Purpose:** Modal for sharing reports via email
**Location:** `src/components/reports/ReportShareModal.tsx`

**Props:**
- `reportId` (string) - Report ID
- `onShare` (function) - Share callback
- `onClose` (function) - Close handler

**Features:**
- Recipient email input (multi)
- Optional message
- Expiry date selector
- Permission options (view only, download)
- Send preview

### Wireframes / Mockups

[Link to Figma Design - Reporting Module](https://figma.com/file/hsbc-portal-reporting)

---

## Security Requirements

### Authentication & Authorization

- **Authentication Method:** JWT via SSO
- **Required Roles:**
  - `viewer` - View reports for assigned clients
  - `operations` - Generate and share reports
  - `admin` - Full access including schedules and templates
- **Client-Level Access:** Users only see/generate reports for assigned clients
- **Signed URLs:** For client access without portal login (time-limited, single-use optional)

### Data Protection

- **Encryption:** TLS 1.2+ for all transfers
- **Storage Encryption:** GCS server-side encryption
- **Report Expiration:** Auto-delete reports after 90 days (configurable)
- **Access Control:** Signed URLs for external sharing

### Audit & Compliance

- **Logging:** All report generation logged
- **Access Tracking:** Every report view/download logged
- **Distribution Tracking:** Email opens and link clicks tracked
- **Retention:** Report access logs retained for 7 years

---

## Performance Requirements

### Response Times

- **Report Generation:** < 2 minutes for standard reports (p95)
- **Report List:** < 1 second to load (p95)
- **Report Download:** < 5 seconds to initiate (p95)
- **Report Preview:** < 3 seconds to display (p95)

### Throughput

- **Concurrent Generation:** 10 simultaneous report jobs
- **Scheduled Reports:** 100 reports per morning batch
- **Downloads:** 50 concurrent downloads

### Scalability

- **Report Storage:** 10,000 reports (automatic cleanup after 90 days)
- **Generation Queue:** Cloud Tasks for job management
- **Scaling:** Horizontal scaling of report service

---

## Infrastructure Requirements

### Compute Resources

- **Report Service:** Cloud Run (2 vCPU, 4GB RAM, 2-10 instances)
- **PDF Service:** Cloud Run (2 vCPU, 4GB RAM, 1-5 instances)
- **Excel Service:** Cloud Run (1 vCPU, 2GB RAM, 1-5 instances)

### Storage Requirements

- **Database:** CloudSQL - Report metadata (50GB)
- **File Storage:** Cloud Storage - Generated reports (500GB with lifecycle)
- **Templates:** Cloud Storage - Report templates (1GB)

---

## Dependencies

### External Services

| Service | Purpose | SLA Impact | Fallback Strategy |
|---------|---------|------------|-------------------|
| Clearwater | Report data source | High | Queue report, retry when available |
| SendGrid | Email distribution | Medium | Store notification, retry delivery |

### Internal Services

- **Auth Service** - Required for JWT validation
- **Client Service** - Required for client information
- **Mandate Service** - Required for mandate details
- **Document Inventory** - Report storage integration

---

## Testing Requirements

### Unit Tests

- [ ] Report generation logic
- [ ] Template rendering
- [ ] Data transformation
- [ ] Schedule calculation
- [ ] File format conversion
- [ ] Target coverage: 80%+

### Integration Tests

- [ ] Clearwater data integration
- [ ] PDF generation
- [ ] Excel generation
- [ ] Email sending
- [ ] Storage operations
- [ ] Scheduled job execution

### Performance Tests

- [ ] Report generation under load
- [ ] Concurrent generation (10 reports)
- [ ] Large report generation (50+ pages)
- [ ] Download performance

### User Acceptance Testing

- [ ] Test all report templates
- [ ] Validate report accuracy vs. source
- [ ] Test scheduled generation
- [ ] Test email distribution
- [ ] Test client access via signed URLs

---

## AI Build Instructions

### Step-by-Step Implementation

1. **Set up report templates**
   - Create Jinja2 templates for each report type
   - Design PDF layouts with CSS
   - Create Excel templates with formulas
   - Store templates in Cloud Storage

2. **Build Clearwater data service**
   - Implement data extraction API
   - Transform data for report templates
   - Add caching for performance
   - Handle missing data gracefully

3. **Implement report generation**
   - Create report generation service
   - Integrate template engine
   - Build PDF generation (WeasyPrint or Puppeteer)
   - Build Excel generation (OpenPyXL)
   - Add job queue (Cloud Tasks)

4. **Build report management**
   - Create Report data model
   - Implement metadata storage
   - Add file upload to Cloud Storage
   - Generate signed URLs for downloads

5. **Implement scheduling**
   - Create ReportSchedule data model
   - Build cron job handler (Cloud Scheduler)
   - Implement schedule evaluation
   - Add distribution logic

6. **Build API endpoints**
   - POST /reports/generate
   - GET /reports (with filters)
   - GET /reports/{id}/download
   - POST /reports/schedules
   - POST /reports/{id}/share

7. **Build frontend**
   - ReportGenerator page with form
   - ReportLibrary with grid view
   - ReportScheduler with CRUD
   - ReportPreview with PDF viewer
   - Share modal

8. **Implement email distribution**
   - SendGrid integration
   - Email template design
   - Signed URL generation
   - Track email opens and clicks

9. **Add monitoring**
   - Report generation metrics
   - Success/failure rates
   - Generation time tracking
   - Storage usage monitoring

### Common Pitfalls

- ⚠️ **Don't generate synchronously** - Use job queue
- ⚠️ **Don't store reports forever** - Implement lifecycle policies
- ⚠️ **Don't skip data validation** - Verify Clearwater data before rendering
- ⚠️ **Don't hardcode templates** - Make them configurable
- ⚠️ **Don't forget error handling** - Reports can fail for many reasons
- ⚠️ **Don't skip access logging** - Critical for audit trail

---

## Deployment

### Deployment Strategy

- **Approach:** Blue-green with canary
- **Rollback Plan:** Revert if generation failure rate > 10%
- **Feature Flags:**
  - Report generation (can disable if issues)
  - Scheduled reports
  - Email distribution

### Monitoring & Alerting

**Metrics:**
- Report generation time (p50, p95)
- Generation success rate
- Storage usage
- Download rate
- Email delivery rate
- Scheduled job execution

**Alerts:**
- Generation failure rate > 10%
- Generation time > 5 minutes
- Storage > 80% capacity
- Scheduled job missed
- Email delivery failure > 5%

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-07 | Product Team | Initial specification approved |
