---
# Jira/Confluence Metadata
confluence:
  space: HSBCSPEC
  parent: Feature Specifications
  labels: [feature-spec, mvp, dashboard, analytics]

jira:
  project: HSBC
  issue_type: Epic
  components: [Frontend, Backend, Integration]
  labels: [feature, mvp, kpi, analytics]
  custom_fields:
    deliverable: "D1.3"
    work_package: "WP2"
    complexity: 7
    estimated_hours: 100

# Document Metadata
title: "Feature: KPI Management Dashboard"
status: approved
version: 1.0
author: Product Team
created: 2025-09-23
last_updated: 2025-10-07
reviewers: [Product Manager, Technical Lead, Investment Team Lead]
related_docs:
  - specifications/architecture/system-overview
  - requirements/functional-requirements/kpi-dashboard
  - specifications/features/client-reporting
---

# Feature: KPI Management Dashboard

## Overview

A comprehensive dashboard for viewing Key Performance Indicators (KPIs) related to investment mandates, integrated with Clearwater analytics platform and Qlik Sense for advanced visualization. The dashboard provides real-time or near-real-time insights into portfolio performance, risk metrics, and benchmark comparisons.

**Status:** Approved
**Target Release:** MVP Phase 1
**Priority:** High

---

## Business Context

### Problem Statement

Portfolio directors and investment analysts currently access performance data through multiple disconnected systems:
- Clearwater for raw performance data and attribution
- Qlik Sense for pre-built dashboards
- Excel spreadsheets for custom analysis
- Email reports for historical data

This fragmentation creates:
- **Time Waste:** 30-60 minutes daily switching between systems
- **Data Inconsistency:** Different systems may show different values
- **Analysis Delays:** Cannot quickly answer client questions
- **Limited Context:** Performance data disconnected from mandate details
- **Poor Mobile Access:** Cannot review performance on-the-go

### User Stories

- **As a** Portfolio Director
  **I want to** view real-time performance metrics for all my mandates in one place
  **So that** I can quickly identify portfolios requiring attention

- **As a** Client Servicing Representative
  **I want to** access current performance data during client calls
  **So that** I can answer questions immediately without callbacks

- **As an** Investment Analyst
  **I want to** compare performance across multiple time periods and benchmarks
  **So that** I can identify trends and anomalies

- **As a** Risk Officer
  **I want to** monitor risk metrics and ensure portfolios stay within guidelines
  **So that** we maintain compliance with investment mandates

### Success Metrics

- **Access Speed:** KPI data visible in < 2 seconds (p95)
- **Data Freshness:** T+1 data (updated daily by 9 AM HKT)
- **User Adoption:** 90% of portfolio directors using dashboard daily
- **Time Savings:** 50% reduction in time spent gathering performance data
- **Mobile Usage:** 40% of views from mobile devices

### Acceptance Criteria

- [ ] Display key performance metrics (returns, risk, benchmarks)
- [ ] Integration with Clearwater for performance data
- [ ] Embedded Qlik Sense dashboards with SSO
- [ ] Time period selection (MTD, QTD, YTD, 1Y, 3Y, custom)
- [ ] Client/mandate filtering
- [ ] Export to PDF and Excel
- [ ] Mobile-responsive design
- [ ] Real-time alerts for threshold breaches
- [ ] Historical trend visualization

---

## Technical Specification

### System Architecture

**Components Involved:**
- **Frontend (React)** - Dashboard UI, charts, filters, mobile-responsive
- **Backend API (Cloud Run)** - KPI aggregation, caching, data transformation
- **Clearwater Integration (Cloud Run)** - API client for Clearwater data
- **Qlik Integration** - SSO and iframe embedding
- **Cache Layer (Redis)** - Performance data cache
- **Database (CloudSQL)** - KPI definitions, alerts, user preferences
- **Data Pipeline (Dataflow)** - Daily ETL from Clearwater

**Integration Points:**
- Clearwater Analytics - Performance data, attribution, risk metrics
- Qlik Sense - Advanced visualizations and embedded dashboards
- FactSet - Benchmark data and market indices (future)

**Data Flow:**
```
Daily ETL Process:
  ↓
Clearwater API → Dataflow → BigQuery → CloudSQL
  ↓
KPI Aggregation Tables
  ↓
Cache in Redis (1-hour TTL)

Real-Time Access:
  ↓
User Request → API → Check Cache → Return Data
  ↓
Cache Miss → Query Database → Cache Result → Return

Qlik Embedding:
  ↓
User Request → Generate SSO Token → Embed Qlik Dashboard → Display
```

### Data Model

#### Entities

**Entity Name:** `PortfolioPerformance`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| performance_id | UUID | Yes | Primary key | Unique |
| mandate_id | UUID | Yes | Foreign key to Mandate | Valid mandate |
| client_id | UUID | Yes | Foreign key to Client | Valid client |
| as_of_date | Date | Yes | Performance date | Not in future |
| period_type | Enum | Yes | Period (MTD, QTD, YTD, etc.) | Valid enum |
| total_return_pct | Decimal | Yes | Total return % | -100 to 10000 |
| benchmark_return_pct | Decimal | No | Benchmark return % | -100 to 10000 |
| excess_return_pct | Decimal | No | Return vs benchmark | Computed |
| volatility_pct | Decimal | No | Portfolio volatility | 0 to 1000 |
| sharpe_ratio | Decimal | No | Risk-adjusted return | Can be negative |
| portfolio_value | Decimal | Yes | Total portfolio value | Positive |
| nav_per_unit | Decimal | No | Net asset value per unit | Positive |
| cash_position_pct | Decimal | No | Cash % of portfolio | 0 to 100 |
| data_source | String | Yes | Source system | max 50 chars |
| created_at | Timestamp | Yes | Record creation | Auto-generated |
| updated_at | Timestamp | Yes | Last update | Auto-updated |

**Entity Name:** `PerformanceAttribution`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| attribution_id | UUID | Yes | Primary key | Unique |
| performance_id | UUID | Yes | Foreign key to PortfolioPerformance | Valid performance |
| mandate_id | UUID | Yes | Foreign key to Mandate | Valid mandate |
| as_of_date | Date | Yes | Attribution date | Not in future |
| asset_class | String | Yes | Asset class | max 100 chars |
| sector | String | No | Sector | max 100 chars |
| attribution_return_pct | Decimal | Yes | Attribution contribution | Any decimal |
| allocation_effect_pct | Decimal | No | Allocation effect | Any decimal |
| selection_effect_pct | Decimal | No | Selection effect | Any decimal |
| interaction_effect_pct | Decimal | No | Interaction effect | Any decimal |
| created_at | Timestamp | Yes | Record creation | Auto-generated |

**Entity Name:** `RiskMetrics`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| risk_id | UUID | Yes | Primary key | Unique |
| mandate_id | UUID | Yes | Foreign key to Mandate | Valid mandate |
| as_of_date | Date | Yes | Risk metric date | Not in future |
| value_at_risk_95 | Decimal | No | VaR 95% confidence | Positive |
| value_at_risk_99 | Decimal | No | VaR 99% confidence | Positive |
| tracking_error | Decimal | No | Tracking error vs benchmark | Positive |
| beta | Decimal | No | Portfolio beta | Any decimal |
| alpha | Decimal | No | Portfolio alpha | Any decimal |
| max_drawdown_pct | Decimal | No | Maximum drawdown | Negative or 0 |
| concentration_risk | Decimal | No | Concentration measure | 0 to 100 |
| created_at | Timestamp | Yes | Record creation | Auto-generated |

**Entity Name:** `KPIAlert`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| alert_id | UUID | Yes | Primary key | Unique |
| mandate_id | UUID | Yes | Foreign key to Mandate | Valid mandate |
| user_id | UUID | Yes | User to alert | Valid user |
| metric_name | String | Yes | Metric to monitor | max 100 chars |
| condition | Enum | Yes | Alert condition | above, below, equal, change |
| threshold_value | Decimal | Yes | Threshold to trigger | Any decimal |
| current_value | Decimal | No | Current metric value | Any decimal |
| status | Enum | Yes | Alert status | active, triggered, acknowledged, disabled |
| triggered_at | Timestamp | No | When alert triggered | Auto-set |
| acknowledged_at | Timestamp | No | When acknowledged | User action |
| created_at | Timestamp | Yes | Alert creation | Auto-generated |

#### Relationships

- `PortfolioPerformance` belongs to `Mandate` (many-to-one)
- `PortfolioPerformance` belongs to `Client` (many-to-one)
- `PortfolioPerformance` has many `PerformanceAttribution` (one-to-many)
- `RiskMetrics` belongs to `Mandate` (many-to-one)
- `KPIAlert` belongs to `Mandate` (many-to-one)
- `KPIAlert` belongs to `User` (many-to-one)

### API Contracts

#### Endpoint 1: Get Portfolio Performance Summary

**Method:** `GET`
**Path:** `/api/v1/kpi/performance/summary`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[viewer, approver, operations, admin]` + client access check

**Query Parameters:**
```
client_id: "uuid" (optional - filter by client)
mandate_id: "uuid" (optional - filter by mandate)
period: "MTD" (MTD, QTD, YTD, 1Y, 3Y, 5Y, custom)
start_date: "2025-01-01" (required if period=custom)
end_date: "2025-10-07" (required if period=custom)
benchmark: true (include benchmark comparison)
```

**Response (200 OK):**
```json
{
  "as_of_date": "2025-10-06",
  "data_timestamp": "2025-10-07T06:00:00Z",
  "period": "YTD",
  "summary": {
    "total_aum": 2500000000.00,
    "total_mandates": 12,
    "avg_return_pct": 8.5,
    "avg_benchmark_return_pct": 7.2,
    "avg_excess_return_pct": 1.3,
    "outperforming_mandates": 9,
    "underperforming_mandates": 3
  },
  "mandates": [
    {
      "mandate_id": "mandate-uuid-1",
      "mandate_name": "HSBC Life Fund A",
      "client_id": "client-uuid",
      "client_name": "HSBC Life Insurance",
      "portfolio_value": 500000000.00,
      "total_return_pct": 9.2,
      "benchmark_return_pct": 7.5,
      "excess_return_pct": 1.7,
      "volatility_pct": 12.3,
      "sharpe_ratio": 0.75,
      "ytd_return_pct": 9.2,
      "qtd_return_pct": 3.1,
      "mtd_return_pct": 1.2,
      "status": "outperforming",
      "risk_status": "within_limits"
    }
  ],
  "cache_info": {
    "cached": true,
    "cache_age_seconds": 450
  }
}
```

**Error Responses:**
- `400 Bad Request` - Invalid period or date range
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - User lacks access to requested clients
- `500 Internal Server Error` - Data retrieval failed

#### Endpoint 2: Get Detailed Performance Metrics

**Method:** `GET`
**Path:** `/api/v1/kpi/performance/{mandate_id}`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[viewer, approver, operations, admin]` + mandate access check

**Path Parameters:**
```
mandate_id: "mandate-uuid-1"
```

**Query Parameters:**
```
period: "YTD" (MTD, QTD, YTD, 1Y, 3Y, 5Y, custom)
start_date: "2025-01-01" (for custom period)
end_date: "2025-10-07" (for custom period)
include_attribution: true (include performance attribution)
include_risk: true (include risk metrics)
```

**Response (200 OK):**
```json
{
  "mandate_id": "mandate-uuid-1",
  "mandate_name": "HSBC Life Fund A",
  "client_name": "HSBC Life Insurance",
  "as_of_date": "2025-10-06",
  "period": "YTD",
  "performance": {
    "portfolio_value": 500000000.00,
    "nav_per_unit": 115.23,
    "total_return_pct": 9.2,
    "benchmark_return_pct": 7.5,
    "excess_return_pct": 1.7,
    "volatility_pct": 12.3,
    "sharpe_ratio": 0.75,
    "cash_position_pct": 3.5
  },
  "returns_by_period": {
    "mtd": 1.2,
    "qtd": 3.1,
    "ytd": 9.2,
    "1y": 12.5,
    "3y_annualized": 10.8,
    "5y_annualized": 9.5,
    "since_inception": 15.2
  },
  "attribution": [
    {
      "asset_class": "Equities",
      "sector": "Technology",
      "weight_pct": 35.0,
      "return_pct": 15.2,
      "contribution_pct": 5.32,
      "allocation_effect_pct": 0.8,
      "selection_effect_pct": 1.2
    },
    {
      "asset_class": "Fixed Income",
      "sector": "Corporate Bonds",
      "weight_pct": 45.0,
      "return_pct": 4.8,
      "contribution_pct": 2.16,
      "allocation_effect_pct": -0.3,
      "selection_effect_pct": 0.5
    }
  ],
  "risk_metrics": {
    "value_at_risk_95": 2500000.00,
    "value_at_risk_99": 5000000.00,
    "tracking_error": 2.8,
    "beta": 0.95,
    "alpha": 1.5,
    "max_drawdown_pct": -8.5,
    "concentration_risk": 15.2
  },
  "historical_nav": [
    {
      "date": "2025-01-01",
      "nav": 105.50
    },
    {
      "date": "2025-02-01",
      "nav": 107.20
    }
  ]
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - User lacks access to this mandate
- `404 Not Found` - Mandate not found
- `500 Internal Server Error` - Data retrieval failed

#### Endpoint 3: Get Qlik Sense SSO Token

**Method:** `POST`
**Path:** `/api/v1/kpi/qlik/sso-token`
**Authentication:** Required (JWT)
**Authorization:** Any authenticated user

**Request Body:**
```json
{
  "dashboard_id": "qlik-dashboard-id",
  "mandate_ids": ["mandate-uuid-1", "mandate-uuid-2"]
}
```

**Response (200 OK):**
```json
{
  "sso_token": "qlik-sso-token-xyz...",
  "embed_url": "https://qlik.hsbc.com/sense/app/dashboard-id?token=...",
  "expires_at": "2025-10-07T13:00:00Z"
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - User lacks access to Qlik
- `500 Internal Server Error` - Qlik SSO failed

#### Endpoint 4: Configure KPI Alert

**Method:** `POST`
**Path:** `/api/v1/kpi/alerts`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[operations, admin]`

**Request Body:**
```json
{
  "mandate_id": "mandate-uuid-1",
  "metric_name": "total_return_pct",
  "condition": "below",
  "threshold_value": 5.0,
  "notification_method": "email"
}
```

**Response (201 Created):**
```json
{
  "alert_id": "alert-uuid",
  "mandate_id": "mandate-uuid-1",
  "mandate_name": "HSBC Life Fund A",
  "metric_name": "total_return_pct",
  "condition": "below",
  "threshold_value": 5.0,
  "status": "active",
  "created_at": "2025-10-07T12:00:00Z"
}
```

**Error Responses:**
- `400 Bad Request` - Invalid alert configuration
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - Insufficient permissions
- `500 Internal Server Error` - Alert creation failed

#### Endpoint 5: Export Performance Report

**Method:** `POST`
**Path:** `/api/v1/kpi/export`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[viewer, approver, operations, admin]` + mandate access

**Request Body:**
```json
{
  "mandate_ids": ["mandate-uuid-1", "mandate-uuid-2"],
  "period": "YTD",
  "format": "pdf",
  "include_attribution": true,
  "include_charts": true
}
```

**Response (202 Accepted):**
```json
{
  "export_id": "export-uuid",
  "status": "processing",
  "estimated_completion": "2025-10-07T12:05:00Z",
  "status_url": "/api/v1/kpi/export/export-uuid/status"
}
```

**Status Check Response (200 OK):**
```json
{
  "export_id": "export-uuid",
  "status": "completed",
  "download_url": "/api/v1/kpi/export/export-uuid/download",
  "expires_at": "2025-10-08T12:00:00Z"
}
```

**Error Responses:**
- `400 Bad Request` - Invalid export request
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - User lacks access to mandates
- `500 Internal Server Error` - Export generation failed

### Frontend Components

#### Component 1: KPIDashboard

**Purpose:** Main KPI dashboard page with summary cards and charts
**Location:** `src/pages/KPIDashboard.tsx`

**Props:** None

**State:**
- `performanceData` - Performance metrics
- `selectedPeriod` - Current time period (MTD, QTD, etc.)
- `selectedMandates` - Filtered mandates
- `loading` - Loading state
- `chartView` - Current chart type (returns, risk, attribution)

**User Flow:**
1. User navigates to KPI Dashboard
2. Dashboard loads summary for all accessible mandates
3. User selects time period from dropdown
4. Charts update to show selected period
5. User can filter by client or mandate
6. User clicks mandate card to see detailed view
7. User can export to PDF/Excel

#### Component 2: PerformanceCard

**Purpose:** Card showing key performance metrics for a mandate
**Location:** `src/components/kpi/PerformanceCard.tsx`

**Props:**
- `mandate` (MandatePerformance) - Performance data
- `period` (string) - Time period
- `onClick` (function) - Click handler

**Features:**
- Return percentage with trend indicator
- Benchmark comparison
- Excess return highlight
- Risk indicator (traffic light)
- Sparkline chart of historical performance
- Status badge (outperforming/underperforming)

#### Component 3: PerformanceChart

**Purpose:** Interactive chart showing performance trends
**Location:** `src/components/kpi/PerformanceChart.tsx`

**Props:**
- `data` (PerformanceData[]) - Historical performance data
- `chartType` (string) - Chart type (line, bar, area)
- `showBenchmark` (boolean) - Include benchmark line

**Features:**
- Zoomable time range
- Hover tooltips with details
- Toggle benchmark on/off
- Export chart as image
- Responsive design

#### Component 4: QlikEmbed

**Purpose:** Embedded Qlik Sense dashboard with SSO
**Location:** `src/components/kpi/QlikEmbed.tsx`

**Props:**
- `dashboardId` (string) - Qlik dashboard ID
- `mandateIds` (string[]) - Mandates to filter
- `height` (string) - Iframe height

**Features:**
- Automatic SSO token generation
- Full-screen mode
- Loading indicator
- Error handling
- Auto-refresh token before expiry

#### Component 5: AlertConfiguration

**Purpose:** Modal for configuring KPI alerts
**Location:** `src/components/kpi/AlertConfiguration.tsx`

**Props:**
- `mandateId` (string) - Mandate ID
- `onSave` (function) - Save callback
- `onClose` (function) - Close callback

**Features:**
- Metric selection dropdown
- Condition selection (above/below/equal)
- Threshold input
- Notification method (email/SMS/in-app)
- Alert preview

### Wireframes / Mockups

[Link to Figma Design - KPI Dashboard](https://figma.com/file/hsbc-portal-kpi-dashboard)

---

## Security Requirements

### Authentication & Authorization

- **Authentication Method:** JWT via SSO
- **Required Roles:**
  - `viewer` - View KPIs for assigned clients
  - `operations` - View all + configure alerts
  - `admin` - Full access including data management
- **Client-Level Access:** Users only see KPIs for their assigned clients/mandates

### Data Protection

- **Encryption:** TLS 1.2+ for all API calls
- **Qlik SSO Security:** Time-limited tokens (30-minute expiry)
- **Export Security:** Generated files deleted after 24 hours

### Audit & Compliance

- **Logging:** All KPI data access logged
- **Export Tracking:** PDF/Excel exports logged with user and timestamp
- **Alert History:** All alert triggers and acknowledgments logged

---

## Performance Requirements

### Response Times

- **Dashboard Load:** < 2 seconds for initial load (p95)
- **Period Change:** < 1 second to reload data (p95)
- **Detailed View:** < 1.5 seconds to load (p95)
- **Chart Rendering:** < 500ms (p95)
- **Export Generation:** < 30 seconds for PDF (p95)

### Throughput

- **Concurrent Users:** 200 simultaneous dashboard users
- **API Requests:** 500 requests per second
- **Export Requests:** 20 concurrent exports

### Scalability

- **Data Volume:** 10 years of daily performance history per mandate
- **Caching Strategy:**
  - Summary data: 1-hour cache TTL
  - Detailed data: 30-minute cache TTL
  - Historical data: 24-hour cache TTL
  - Cache warming: Pre-load popular mandates

---

## Infrastructure Requirements

### Compute Resources

- **KPI API Service:** Cloud Run (2 vCPU, 4GB RAM, 5-20 instances)
- **Clearwater Integration:** Cloud Run (1 vCPU, 2GB RAM, 2-5 instances)
- **Export Service:** Cloud Run (2 vCPU, 4GB RAM, 2-10 instances)

### Storage Requirements

- **Database:** CloudSQL - Performance data (200GB)
- **Data Warehouse:** BigQuery - Historical analytics (500GB)
- **Cache:** Redis (Memorystore) - 4GB for KPI cache
- **Export Storage:** Cloud Storage - Temporary (auto-delete after 24 hours)

### Data Pipeline

- **ETL:** Dataflow job runs daily at 6 AM HKT
- **Duration:** < 30 minutes for full refresh
- **Fallback:** Clearwater API for real-time queries if ETL delayed

---

## Dependencies

### External Services

| Service | Purpose | SLA Impact | Fallback Strategy |
|---------|---------|------------|-------------------|
| Clearwater | Performance data source | High | Show cached data with timestamp, alert users |
| Qlik Sense | Advanced visualizations | Medium | Basic charts in portal, link to Qlik directly |
| FactSet | Benchmark data | Low | Use cached benchmarks from previous day |

### Internal Services

- **Auth Service** - Required for JWT validation
- **Client Service** - Required for client information
- **Mandate Service** - Required for mandate details
- **Notification Service** - Optional for alerts

---

## Testing Requirements

### Unit Tests

- [ ] Performance calculation logic
- [ ] Attribution calculations
- [ ] Risk metric computations
- [ ] Alert condition evaluation
- [ ] Data transformation functions
- [ ] Target coverage: 85%+

### Integration Tests

- [ ] Clearwater API integration (with mock)
- [ ] Qlik SSO token generation
- [ ] Data pipeline (ETL)
- [ ] Cache behavior
- [ ] Export generation (PDF, Excel)

### Performance Tests

- [ ] Load testing: 200 concurrent users
- [ ] Dashboard load time under load
- [ ] Chart rendering performance
- [ ] Export generation at scale
- [ ] Cache hit rate validation

### User Acceptance Testing

- [ ] Test with real Clearwater data
- [ ] Validate calculations vs. source
- [ ] Test all time periods
- [ ] Test export formats
- [ ] Validate mobile experience
- [ ] Test Qlik embedding

---

## AI Build Instructions

### Reference Implementations

- **Chart Library:** Use Recharts or Chart.js for performance charts
- **Export:** Use jsPDF for PDF generation, ExcelJS for Excel
- **ETL:** Use Apache Beam / Dataflow for data pipeline

### Step-by-Step Implementation

1. **Set up data pipeline**
   - Create Dataflow job to extract from Clearwater API
   - Transform data to performance metrics
   - Load into BigQuery and CloudSQL
   - Schedule daily at 6 AM HKT

2. **Build KPI data models**
   - Create tables: PortfolioPerformance, PerformanceAttribution, RiskMetrics, KPIAlert
   - Add indexes for fast queries
   - Create database migration

3. **Implement Clearwater integration**
   - Create REST API client for Clearwater
   - Implement authentication
   - Build data transformation layer
   - Add caching

4. **Build KPI API endpoints**
   - GET /kpi/performance/summary - with caching
   - GET /kpi/performance/{mandate_id} - detailed view
   - POST /kpi/alerts - alert configuration
   - POST /kpi/export - report generation

5. **Implement caching strategy**
   - Redis cache for performance data
   - Multi-level cache (summary, detail, historical)
   - Cache invalidation on data refresh

6. **Build frontend dashboard**
   - KPIDashboard page with summary cards
   - Performance charts using Recharts
   - Period selector and filters
   - Real-time updates (optional)

7. **Implement Qlik integration**
   - SSO token generation endpoint
   - QlikEmbed component with iframe
   - Token refresh logic
   - Error handling

8. **Build export functionality**
   - PDF generation service
   - Excel generation service
   - Async job processing
   - Download link generation

9. **Implement alerts**
   - Alert configuration UI
   - Alert evaluation engine (cron job)
   - Notification delivery
   - Alert management

10. **Add monitoring**
    - Dashboard load time tracking
    - ETL job monitoring
    - Cache hit rate
    - Export generation time

### Common Pitfalls

- ⚠️ **Don't query Clearwater in real-time** - Use cached ETL data
- ⚠️ **Don't cache stale data too long** - Balance freshness vs. performance
- ⚠️ **Don't expose raw Clearwater data** - Transform and aggregate
- ⚠️ **Don't skip data validation** - Verify calculations match source
- ⚠️ **Don't forget mobile optimization** - Charts must work on tablets
- ⚠️ **Don't generate exports synchronously** - Use async job queue

---

## Deployment

### Deployment Strategy

- **Approach:** Rolling deployment with canary
- **Rollback Plan:** Revert if cache hit rate < 80% or load time > 5 seconds
- **Feature Flags:**
  - Qlik embedding (can disable if SSO issues)
  - Real-time updates (can use cached only)
  - Export functionality

### Migration Steps

1. **Deploy data pipeline** to production
2. **Run initial ETL** to populate data
3. **Validate data accuracy** against Clearwater
4. **Deploy API services** with caching
5. **Deploy frontend** with feature flags disabled
6. **Enable features** gradually (alerts → export → Qlik)
7. **Monitor performance** and adjust cache TTLs

### Monitoring & Alerting

**Metrics:**
- Dashboard load time (p50, p95, p99)
- API response time
- Cache hit rate
- ETL job duration
- Export generation time
- Clearwater API latency
- Data freshness (last ETL timestamp)

**Alerts:**
- Dashboard load time > 3 seconds (p95) for 5 minutes
- ETL job failed or delayed > 1 hour
- Cache hit rate < 70%
- Export generation failures > 5%
- Clearwater API errors > 10/minute

**Dashboard:** [Link to Stackdriver: HSBC Portal - KPI Service]

---

## Open Questions

None - all questions resolved during design.

---

## References

- [HSBC Technical Requirements Document](../../hsbc-tech-doc.md)
- [Clearwater API Documentation](internal-link)
- [Qlik Sense Embedding Guide](internal-link)
- [Performance Calculation Standards](internal-link)

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-07 | Product Team | Initial specification approved |
