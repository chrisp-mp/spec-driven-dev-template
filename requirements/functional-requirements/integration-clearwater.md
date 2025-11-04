---
# Jira/Confluence Metadata
confluence:
  space: HSBCREQ
  parent: Functional Requirements
  labels: [integration, clearwater, data-pipeline, mvp]

jira:
  project: HSBC
  issue_type: Story
  components: [Integrations, Data Pipeline]
  labels: [integration, clearwater, mvp]
  custom_fields:
    deliverable: "D1.1"
    work_package: "WP1"

# Document Metadata
title: "Functional Requirement: Clearwater Analytics Integration"
status: draft
version: 1.0
author: Technical Team
created: 2025-10-23
last_updated: 2025-10-23
reviewers:
  - Wilson C W TAI (Lead Architect)
  - Amardeep Swami (Technical Specialist)
  - Edgar Gehringer (Sponsor)
related_docs:
  - requirements/business-requirements/client-portal-mvp.md
  - specifications/integrations/clearwater-integration-spec.md
---

# Functional Requirement: Clearwater Analytics Integration

## Executive Summary

Clearwater Analytics is the system of record for portfolio performance, risk analytics, and AUM data. This integration is **CRITICAL** for the Client Portal MVP, providing the foundation for KPI dashboards, client reporting, and performance analytics.

**Integration Type:** ETL Pipeline + API Access
**Priority:** Must Have (MVP)
**Complexity:** High
**Dependencies:** Clearwater vendor cooperation, data schema documentation

---

## Business Context

### Purpose

Clearwater Analytics provides:
- **Portfolio Performance Data:** Daily returns, cumulative returns, benchmarks
- **Risk Analytics:** VaR, volatility, tracking error, factor exposures, attribution
- **AUM Data:** Assets under management by mandate, client, strategy
- **Position Data:** Holdings, transactions, cash flows
- **Fees Data:** AUM basis for fee calculations

Without Clearwater data, the portal cannot:
- Display KPI dashboards for portfolio managers
- Generate client performance reports
- Calculate fees and billing
- Provide risk analytics to operations teams

### Current State

**Existing Clearwater Usage:**
- HSBC AM currently uses Clearwater for performance and accounting
- Data accessed via manual exports and limited reporting interfaces
- Multiple users extract the same data repeatedly
- No real-time API access for operational systems
- Data reconciliation issues between Clearwater and other systems

**Pain Points:**
- Data latency: Reports not available until late morning (target: 6:00 AM HKT)
- Manual data extraction: Users download Excel files for analysis
- No automation: Cannot build workflows dependent on Clearwater data
- Inconsistent data: Different users see different snapshots
- Limited API access: Existing integrations are batch-only

### Desired Future State

**Portal Integration Goals:**
- **Automated ETL Pipeline:** Daily data refresh by 6:00 AM HKT (99% SLA)
- **API Access:** Real-time queries for on-demand reporting
- **Single Source of Truth:** Portal becomes primary interface to Clearwater data
- **Data Quality:** Validated data with quality checks and alerts
- **Self-Service Analytics:** Users access data without manual exports

---

## Integration Architecture Decision

### Option 1: Embedded Clearwater Interface (Iframe)
**Description:** Embed Clearwater's native interface directly in portal
- **Pros:** Quick implementation, no custom UI development, Clearwater maintains features
- **Cons:** Inconsistent UX, limited customization, SSO complexity, performance issues
- **Recommendation:** ❌ Not Recommended

### Option 2: Batch ETL Pipeline + Custom UI (RECOMMENDED)
**Description:** Nightly ETL extracts data to portal database, custom UI for display
- **Pros:** Full UX control, performant, enables offline analytics, data validation, custom workflows
- **Cons:** Requires custom UI development, data sync delays, storage costs
- **Recommendation:** ✅ **RECOMMENDED FOR MVP**

### Option 3: Real-Time API Only
**Description:** Portal queries Clearwater API in real-time for all data needs
- **Pros:** Always current data, no data storage
- **Cons:** API rate limits, latency, dependency on Clearwater uptime, limited offline capability
- **Recommendation:** ⚠️ **Hybrid Approach:** ETL for bulk data + API for on-demand queries

### Selected Approach: Hybrid ETL + API

**MVP Implementation:**
1. **Primary:** Nightly ETL pipeline for dashboard and reporting data
2. **Secondary:** API access for ad-hoc queries and real-time updates
3. **Fallback:** Cached data with staleness warnings if ETL fails

---

## Use Cases

### Use Case 1: Daily KPI Dashboard Refresh

**Actor:** System (Automated)
**Goal:** Refresh KPI dashboard data daily before market open
**Frequency:** Daily (automated)
**Priority:** Critical

**Preconditions:**
- Clearwater has completed nightly processing
- Portal database accessible
- ETL pipeline configured and tested

**Main Flow:**
1. **3:00 AM HKT** - ETL job triggered via scheduler
2. System connects to Clearwater API using service account credentials
3. System retrieves incremental data since last successful run:
   - Portfolio returns (daily, MTD, QTD, YTD)
   - Risk metrics (VaR, volatility, tracking error)
   - AUM by mandate
   - Benchmark returns
   - Attribution data
4. System validates data quality:
   - Check for missing dates
   - Validate return calculations
   - Identify outliers requiring review
   - Compare to previous day for reasonableness
5. System transforms data:
   - Calculate derived metrics (Sharpe ratio, information ratio)
   - Apply business rules
   - Standardize formats
6. System loads data into portal database (transaction)
7. System updates "last refresh" timestamp
8. **6:00 AM HKT** - System confirms successful completion
9. System sends success notification to operations team

**Alternative Flows:**
- **Alt 1: Partial Data Available** - Load available data, flag missing data, alert operations
- **Alt 2: API Rate Limit Hit** - Retry with exponential backoff, extend completion window if needed
- **Alt 3: Data Quality Issues Found** - Load data with quality flags, alert operations for review

**Exception Flows:**
- **Error 1: Clearwater API Down** - Retry 3 times with 5-min intervals, if fails alert operations and use cached data
- **Error 2: Data Validation Failures** - Do not load invalid data, preserve previous day's data, send critical alert
- **Error 3: Database Connection Lost** - Rollback partial transaction, retry from checkpoint, alert IT

**Postconditions:**
- Dashboard data refreshed and available to users
- Data quality report generated
- Audit log entry created with refresh statistics
- Monitoring dashboard shows green status

**Success Criteria:**
- ETL completes by 6:00 AM HKT in 99% of runs
- Data quality checks pass with < 1% error rate
- Zero data loss or corruption incidents

**Acceptance Criteria:**
- [ ] ETL job successfully retrieves all required datasets from Clearwater
- [ ] Data validation rules detect and flag quality issues
- [ ] Database loaded with transactional integrity
- [ ] Users see refreshed data by 6:00 AM HKT
- [ ] Failure alerts sent to operations within 5 minutes
- [ ] Monitoring dashboard tracks ETL status and performance

---

### Use Case 2: Generate Ad-Hoc Client Performance Report

**Actor:** Client Relations Manager
**Goal:** Generate performance report with latest Clearwater data on-demand
**Frequency:** Multiple times daily
**Priority:** High

**Preconditions:**
- User logged in with client access permissions
- ETL pipeline has run successfully (dashboard data available)
- Clearwater API accessible for real-time queries

**Main Flow:**
1. User navigates to Client Reporting module
2. User selects client and report template
3. User configures report parameters:
   - Date range (e.g., Q3 2025)
   - Benchmark selection
   - Include/exclude sections
4. User clicks "Generate Report"
5. System determines data source strategy:
   - **Standard date range (historical):** Use ETL data from portal database (fast)
   - **Current period or custom range:** Query Clearwater API for real-time data
6. System retrieves data:
   - Portfolio returns and attribution
   - Holdings and transactions
   - Benchmark data
   - Risk analytics
7. System generates HSBC-branded PDF report
8. System presents preview to user
9. User approves and sends to client
10. System logs report generation in audit trail

**Alternative Flows:**
- **Alt 1: API Timeout** - Fall back to most recent ETL data with staleness warning displayed
- **Alt 2: Custom Calculations** - User adds custom metrics, system calculates using ETL data
- **Alt 3: Schedule Recurring Report** - User schedules monthly auto-generation

**Exception Flows:**
- **Error 1: Clearwater API Unavailable** - Use ETL data only, show warning "Data as of [last ETL timestamp]"
- **Error 2: Client Permission Denied** - Display error, log security event, do not generate report
- **Error 3: Data Incomplete** - Notify user of missing data, offer partial report with disclaimers

**Postconditions:**
- Report generated and delivered to client
- Report stored in document inventory with version control
- Audit log records report generation and distribution
- User notified of success/failure

**Success Criteria:**
- Report generated in < 5 minutes for 90% of requests
- Data accuracy matches Clearwater source
- User can access report history for regeneration

**Acceptance Criteria:**
- [ ] System intelligently routes to ETL data vs. API based on query characteristics
- [ ] API queries complete within 30 seconds or fall back to ETL data
- [ ] Generated reports match Clearwater calculations (spot-checked)
- [ ] Users can preview reports before sending to clients
- [ ] Report generation logged with data sources used

---

### Use Case 3: Real-Time Portfolio Lookup During Client Meeting

**Actor:** Portfolio Director
**Goal:** Answer client question about current portfolio status during meeting
**Frequency:** As needed (several times per week)
**Priority:** Medium

**Preconditions:**
- User logged in on mobile device (tablet)
- Client meeting in progress
- User has permissions for specific client/mandate

**Main Flow:**
1. Client asks: "What's my current year-to-date return?"
2. User opens portal on tablet
3. User navigates to client's mandate page
4. System displays KPI summary from ETL data (dashboard)
5. User sees YTD return with "Data as of [timestamp]" indicator
6. If data is stale (> 24 hours old), user clicks "Refresh"
7. System queries Clearwater API for real-time update
8. System displays updated YTD return with "Live data" indicator
9. User confidently answers client question

**Alternative Flows:**
- **Alt 1: Drill Down** - User clicks YTD return to see attribution analysis (ETL data)
- **Alt 2: Compare to Benchmark** - User toggles benchmark comparison view

**Exception Flows:**
- **Error 1: API Unavailable** - Show ETL data with staleness warning, apologize to client for delay
- **Error 2: Mobile Connection Lost** - Use cached data, indicate offline mode

**Postconditions:**
- User successfully answers client question
- Client confidence in HSBC maintained
- No manual follow-up required

**Success Criteria:**
- Real-time refresh completes in < 10 seconds
- Mobile interface usable on tablets
- Data accuracy sufficient for client conversations

**Acceptance Criteria:**
- [ ] KPI dashboard shows data freshness timestamp
- [ ] "Refresh" button triggers real-time API call
- [ ] Mobile-responsive design works on tablets
- [ ] Graceful degradation if API unavailable

---

### Use Case 4: Data Quality Alert and Investigation

**Actor:** Operations Manager
**Goal:** Identify and resolve data quality issues from ETL process
**Frequency:** Daily review, occasional investigation
**Priority:** High

**Preconditions:**
- ETL pipeline has completed (successful or with warnings)
- Data quality dashboard configured
- Alerting system enabled

**Main Flow:**
1. **6:30 AM HKT** - Operations Manager receives daily ETL report email
2. Manager opens data quality dashboard in portal
3. Dashboard displays:
   - ETL completion status (green/yellow/red)
   - Data quality metrics (missing data, outliers, validation failures)
   - Comparison to previous day (changes highlighted)
4. Manager identifies warning: "5 mandates missing performance data"
5. Manager clicks warning to see details:
   - List of affected mandates
   - Clearwater API response logs
   - Suggested remediation
6. Manager determines root cause:
   - Clearwater processing delay for 5 mandates (not portal issue)
7. Manager adds note to audit log: "Waiting for Clearwater reprocess"
8. Manager sets follow-up reminder for 9:00 AM
9. **9:00 AM** - Manager re-runs ETL for affected mandates
10. Data quality issue resolved, dashboard shows green

**Alternative Flows:**
- **Alt 1: Critical Data Missing** - Manager escalates to Clearwater vendor, notifies users of delay
- **Alt 2: Outlier Investigation** - Manager drills down to position level, confirms unusual market move (not data error)

**Exception Flows:**
- **Error 1: No Resolution Possible** - Manager flags data as "Under Review", prevents use in client reports

**Postconditions:**
- Data quality issue documented
- Resolution tracked in audit log
- Users notified if data unavailable

**Success Criteria:**
- Operations Manager identifies and resolves 90% of data quality issues before 9:00 AM
- Audit trail provides full investigation history

**Acceptance Criteria:**
- [ ] Data quality dashboard displays actionable metrics
- [ ] Drill-down shows mandate-level and position-level details
- [ ] Manual ETL re-run option available for specific mandates
- [ ] Email alerts sent for critical data quality failures

---

### Use Case 5: Monthly Data Export for Quantitative Analysis

**Actor:** Quantitative Analyst
**Goal:** Export historical Clearwater data for model backtesting
**Frequency:** Monthly
**Priority:** Medium

**Preconditions:**
- ETL pipeline has accumulated historical data (3+ years)
- User has analyst permissions
- Export functionality enabled

**Main Flow:**
1. Analyst navigates to Data Export module
2. Analyst selects data parameters:
   - Mandates: "All Equity Mandates" (15 mandates)
   - Date range: "Last 3 years"
   - Metrics: Returns, volatility, factor exposures
   - Format: CSV
3. Analyst clicks "Export"
4. System queries portal database (ETL data, not API):
   - Retrieves ~10,000 rows across mandates
   - Formats as CSV with headers
5. System generates export file
6. System presents download link
7. Analyst downloads CSV file
8. Analyst imports into Python for backtesting

**Alternative Flows:**
- **Alt 1: API Access** - Analyst uses Python SDK to query portal database directly (future enhancement)
- **Alt 2: Schedule Recurring Export** - Analyst schedules monthly export to email

**Exception Flows:**
- **Error 1: Export Too Large** - System suggests narrower date range or fewer mandates
- **Error 2: Data Incomplete** - System warns of missing data, offers partial export

**Postconditions:**
- Analyst has clean data for modeling
- Export logged in audit trail
- No manual data cleaning required

**Success Criteria:**
- Export completes in < 2 minutes for typical queries
- Data format compatible with Python/R (CSV with consistent headers)
- Minimal data cleaning required

**Acceptance Criteria:**
- [ ] Export functionality supports CSV and Excel formats
- [ ] Large exports handled gracefully (pagination or streaming)
- [ ] Data dictionary provided explaining column definitions
- [ ] Export logging tracks data accessed for compliance

---

## Integration Method: Detailed Specification

### ETL Pipeline Architecture

**Technology Stack:**
- **Orchestration:** Apache Airflow or Azure Data Factory (to be decided)
- **Data Processing:** Python (pandas, numpy) or Apache Spark for large volumes
- **Storage:** Azure SQL Database or PostgreSQL (portal database)
- **Monitoring:** Datadog, Grafana, or Azure Monitor

**Pipeline Stages:**

1. **Extract (E)**
   ```
   Clearwater API → JSON/XML Response → Staging Tables

   Endpoints to call:
   - /api/v1/portfolios/{portfolio_id}/performance
   - /api/v1/portfolios/{portfolio_id}/holdings
   - /api/v1/portfolios/{portfolio_id}/risk
   - /api/v1/benchmarks/{benchmark_id}/returns

   Incremental extraction:
   - Use "last_updated" timestamp to fetch only changed data
   - Full refresh weekly for data quality assurance
   ```

2. **Transform (T)**
   ```
   Staging Tables → Business Logic → Validated Data

   Transformations:
   - Calculate derived metrics (Sharpe, IR, Alpha, Beta)
   - Apply HSBC business rules
   - Standardize formats (dates, decimals, currency)
   - Enrich with metadata (mandate names, client names)

   Validation Rules:
   - Returns between -50% and +50% (daily)
   - No missing dates in series
   - Benchmark data matches mandate specification
   - Position-level data sums to portfolio totals
   ```

3. **Load (L)**
   ```
   Validated Data → Portal Database → Live Tables

   Load Strategy:
   - Transactional: All-or-nothing loading
   - Upsert: Update existing records, insert new
   - Partitioning: By date for performance
   - Indexing: Optimize for dashboard queries

   Database Schema:
   - dim_mandates (dimension table)
   - dim_benchmarks (dimension table)
   - fact_performance (daily returns, cumulative)
   - fact_risk (VaR, volatility, tracking error)
   - fact_aum (assets under management)
   - fact_attribution (performance drivers)
   ```

**Schedule:**
- **Daily ETL:** 3:00 AM HKT (target completion: 6:00 AM HKT)
- **Retry Policy:** 3 retries with 5-minute intervals
- **Timeout:** 2 hours maximum runtime
- **Success Notification:** Sent at 6:00 AM HKT
- **Failure Alert:** Immediate critical alert to operations

**Data Volume Estimates:**
- **Mandates:** ~100-200 mandates
- **Daily Performance Records:** ~200 rows/day
- **Holdings:** ~10,000 positions
- **Historical Depth:** 5 years (retention policy)
- **Database Growth:** ~1GB/year

---

### API Access for Real-Time Queries

**Use Cases for API Access:**
1. Ad-hoc reporting with current-day data
2. Real-time portfolio lookup during client meetings
3. On-demand data refresh if ETL stale
4. Drill-down to position-level data not in ETL

**API Integration:**
```
Portal Backend → REST API → Clearwater
                      ↓
          OAuth 2.0 Authentication
                      ↓
          Rate Limiting: 100 req/min
                      ↓
          Caching: 5-minute TTL
                      ↓
          Response: JSON
```

**API Endpoints Required:**
- `GET /portfolios/{portfolio_id}/performance` - Real-time returns
- `GET /portfolios/{portfolio_id}/holdings` - Current positions
- `GET /portfolios/{portfolio_id}/risk` - Risk metrics
- `GET /portfolios/{portfolio_id}/attribution` - Performance attribution

**Error Handling:**
- **API Timeout:** Fall back to ETL data with staleness warning
- **Rate Limit Hit:** Queue requests, retry with backoff
- **API Down:** Use cached ETL data, alert operations

---

## Data Requirements

### Required Datasets

| Dataset | Update Frequency | Retention | Volume | Priority |
|---------|-----------------|-----------|--------|----------|
| **Portfolio Returns** | Daily | 5 years | ~200 records/day | Critical |
| **Risk Metrics** | Daily | 3 years | ~200 records/day | Critical |
| **AUM** | Daily | 5 years | ~200 records/day | Critical |
| **Holdings** | Daily | 2 years | ~10K positions/day | High |
| **Transactions** | Daily | 7 years | ~500 txns/day | High |
| **Benchmark Returns** | Daily | 5 years | ~50 benchmarks/day | Critical |
| **Attribution** | Monthly | 3 years | ~200 records/month | Medium |
| **Cash Flows** | Daily | 7 years | ~200 records/day | Medium |

### Data Quality Requirements

**Completeness:**
- 100% of mandates have daily performance data
- No gaps in date series (handle holidays, weekends)
- Benchmark data available for all mandates

**Accuracy:**
- Returns match Clearwater source (verified quarterly)
- Derived metrics calculated correctly
- Position-level sums match portfolio totals

**Timeliness:**
- ETL completes by 6:00 AM HKT (99% SLA)
- API queries return in < 30 seconds
- Staleness clearly indicated to users

**Consistency:**
- All users see same data at same time
- No version conflicts between ETL and API data
- Audit trail tracks data lineage

---

## Non-Functional Requirements

### Performance

**REQ-P-001:** ETL Completion Time
- 99% of ETL runs complete by 6:00 AM HKT
- Average runtime: < 2 hours
- Rationale: Users require current data for morning portfolio reviews

**REQ-P-002:** API Response Time
- 95% of API queries return within 30 seconds
- Timeout after 60 seconds with graceful fallback
- Rationale: Real-time user workflows require fast responses

**REQ-P-003:** Dashboard Load Time
- KPI dashboard loads in < 3 seconds
- Data retrieved from portal database (ETL data)
- Rationale: User experience requires responsive dashboards

### Reliability

**REQ-R-001:** ETL Success Rate
- 95% success rate for daily ETL runs
- Automatic retry for transient failures
- Rationale: Business operations depend on daily data refresh

**REQ-R-002:** Data Integrity
- Zero data corruption incidents
- Transactional loading prevents partial updates
- Rationale: Financial data integrity is non-negotiable

**REQ-R-003:** Failover and Recovery
- If Clearwater API unavailable, portal uses cached ETL data
- Data staleness clearly indicated with timestamps
- Operations team alerted within 5 minutes of failure
- Rationale: Portal remains functional during Clearwater outages

### Security

**REQ-S-001:** API Authentication
- Service account with API key or OAuth 2.0 token
- Credentials stored in Azure Key Vault (not codebase)
- Token rotation every 90 days
- Rationale: Secure access to sensitive financial data

**REQ-S-002:** Data Access Logging
- All Clearwater API calls logged with user context
- ETL pipeline logs all data accessed
- Audit trail for compliance and security reviews
- Rationale: Regulatory compliance and security monitoring

**REQ-S-003:** Data Encryption
- Data encrypted in transit (TLS 1.2+)
- Data encrypted at rest in portal database
- Rationale: Protect sensitive client and performance data

---

## Open Questions / Unknowns (HSBC to Confirm)

### Critical (Required for MVP Planning)

1. **Clearwater API Access**
   - **Question:** Does HSBC AM have access to Clearwater APIs, or only UI/manual exports?
   - **Impact:** If no API, entire integration approach must change (manual file uploads?)
   - **Owner:** Wilson TAI / Clearwater vendor team
   - **Decision Needed By:** Week 1

2. **Clearwater API Rate Limits**
   - **Question:** What are the rate limits for Clearwater API? (requests per minute, concurrent connections)
   - **Impact:** May need to throttle requests, extend ETL window, or batch queries differently
   - **Owner:** Clearwater vendor team
   - **Decision Needed By:** Week 2

3. **Data Processing Completion Time**
   - **Question:** What time does Clearwater complete nightly processing? (Target: before 3:00 AM HKT)
   - **Impact:** ETL start time depends on Clearwater readiness; may miss 6:00 AM target
   - **Owner:** Clearwater vendor team / HSBC AM Operations
   - **Decision Needed By:** Week 2

4. **Historical Data Availability**
   - **Question:** How many years of historical data are available via API? (Requirement: 5 years)
   - **Impact:** Initial data load strategy, backtesting capabilities
   - **Owner:** Clearwater vendor team
   - **Decision Needed By:** Month 1

5. **Data Quality Guarantees**
   - **Question:** Does Clearwater provide data quality SLAs? What validation do they perform?
   - **Impact:** Portal validation rules, trust level in source data
   - **Owner:** Clearwater vendor team
   - **Decision Needed By:** Month 1

### Important (Required for Detailed Design)

6. **API Endpoint Documentation**
   - **Question:** What is the complete list of Clearwater API endpoints and data schemas?
   - **Impact:** Cannot design ETL or API integration without endpoint documentation
   - **Owner:** Clearwater vendor team
   - **Decision Needed By:** Month 1

7. **Authentication Method**
   - **Question:** Does Clearwater API use API keys, OAuth 2.0, or another method?
   - **Impact:** Authentication implementation, credential management
   - **Owner:** Clearwater vendor team
   - **Decision Needed By:** Month 1

8. **Incremental vs Full Refresh**
   - **Question:** Does Clearwater API support incremental extraction (last_updated timestamps)?
   - **Impact:** ETL efficiency; full refresh daily vs incremental
   - **Owner:** Clearwater vendor team
   - **Decision Needed By:** Month 1

9. **Data Format**
   - **Question:** What format does Clearwater API return? (JSON, XML, CSV, other)
   - **Impact:** Parsing logic, data transformation complexity
   - **Owner:** Clearwater vendor team
   - **Decision Needed By:** Month 1

10. **Clearwater Downtime Schedule**
    - **Question:** When does Clearwater have planned maintenance? (e.g., monthly windows)
    - **Impact:** ETL schedule, user communication about data delays
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 2

11. **Error Response Format**
    - **Question:** How does Clearwater API indicate errors? (HTTP codes, error messages, retryable vs fatal)
    - **Impact:** Error handling logic, retry strategies
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 2

12. **Data Versioning**
    - **Question:** Can Clearwater data be restated/corrected after initial publication?
    - **Impact:** Versioning strategy, audit trail, report regeneration
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 2

13. **Benchmark Data Access**
    - **Question:** Are benchmark returns available via same API as portfolio data?
    - **Impact:** May need separate integration for benchmark data
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 1

14. **Transaction-Level Data**
    - **Question:** Can we access transaction-level data (buys, sells) via API?
    - **Impact:** Required for some client reports and analyst use cases
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 2

### Nice to Have (Can be deferred)

15. **API Sandbox Environment**
    - **Question:** Does Clearwater provide a sandbox/test environment for API development?
    - **Impact:** Development and testing process, production data protection
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 2

16. **API Monitoring Dashboard**
    - **Question:** Does Clearwater provide API usage/performance dashboard?
    - **Impact:** Monitoring strategy, troubleshooting API issues
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 3

17. **Data Export Limits**
    - **Question:** Are there limits on data export volume per day/month?
    - **Impact:** Analyst data export functionality, backtesting capabilities
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 2

18. **Custom Metric Support**
    - **Question:** Can we request custom calculations from Clearwater (e.g., HSBC-specific metrics)?
    - **Impact:** May need to calculate derived metrics in portal vs source system
    - **Owner:** Clearwater vendor team
    - **Decision Needed By:** Month 3

---

## Risks and Mitigations

| Risk | Probability | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| **Clearwater API not available** (manual exports only) | Medium | Critical | Fallback: Automated file upload/parsing from Clearwater manual exports; significantly reduced functionality |
| **ETL cannot complete by 6:00 AM HKT** (Clearwater processing delayed) | Medium | High | Negotiate earlier Clearwater completion SLA; implement progress dashboard showing "data loading"; adjust user expectations |
| **Data quality issues from Clearwater** | Medium | High | Implement robust validation rules; maintain previous day data as fallback; operations review process before releasing to users |
| **API rate limits restrict real-time queries** | Medium | Medium | Prioritize ETL data over API; cache API responses (5-min TTL); queue and throttle requests |
| **Clearwater schema changes break integration** | Low | High | Version API calls; Clearwater must provide advance notice of breaking changes; comprehensive integration testing |
| **Historical data incomplete** (< 5 years available) | Low | Medium | Accept reduced historical depth initially; request Clearwater backfill; document limitation to users |

---

## Dependencies

- **Dependency 1:** Clearwater API access and credentials
  - Status: Not Started
  - Owner: Clearwater vendor team / HSBC AM IT
  - Required by: Week 1

- **Dependency 2:** Clearwater API documentation
  - Status: Not Started
  - Owner: Clearwater vendor team
  - Required by: Week 2

- **Dependency 3:** Test environment access (Clearwater sandbox)
  - Status: Not Started
  - Owner: Clearwater vendor team
  - Required by: Month 1

- **Dependency 4:** Portal database provisioned
  - Status: Not Started
  - Owner: HSBC IT Infrastructure / Siu Kit FONG
  - Required by: Month 1

- **Dependency 5:** ETL orchestration platform selected
  - Status: Not Started
  - Owner: Wilson TAI (Architecture)
  - Required by: Month 1

---

## Success Criteria

### MVP Success Criteria

- [ ] ETL pipeline successfully extracts all required datasets from Clearwater API
- [ ] Data validation rules detect and flag quality issues before loading to portal database
- [ ] ETL completes by 6:00 AM HKT in 99% of runs over 30-day period
- [ ] KPI dashboards display Clearwater data with < 3 second load time
- [ ] Ad-hoc client reports generated using combination of ETL data and API queries
- [ ] Real-time API queries complete in < 30 seconds or gracefully fall back to ETL data
- [ ] Data quality dashboard provides operations team visibility into ETL status and issues
- [ ] Analyst data export functionality delivers clean CSV files for modeling
- [ ] Zero data corruption or loss incidents during 3-month pilot period
- [ ] Comprehensive audit logging tracks all Clearwater data access

### Post-MVP Enhancements

- [ ] Python SDK for direct database queries (API alternative for analysts)
- [ ] Streaming data updates (sub-daily refresh for high-frequency strategies)
- [ ] Machine learning for anomaly detection in data quality
- [ ] Automated reconciliation between Clearwater and other data sources

---

## Next Steps

### Immediate Actions (Week 1-2)

1. **Clearwater API Discovery Meeting**
   - Schedule kickoff with Clearwater vendor team
   - Request API documentation and sandbox access
   - Confirm API availability and rate limits
   - **Owner:** Wilson TAI / Project Manager

2. **Technical Architecture Design**
   - Select ETL orchestration platform (Airflow vs Azure Data Factory)
   - Design portal database schema for Clearwater data
   - Define data quality validation rules
   - **Owner:** Wilson TAI / Amardeep Swami

3. **Review Open Questions**
   - Distribute questionnaire to Clearwater vendor
   - Schedule follow-up sessions to resolve unknowns
   - Document answers and update this document
   - **Owner:** Business Analyst

### Month 1 Actions

4. **Build ETL Pipeline POC**
   - Implement basic Extract-Transform-Load for one mandate
   - Test data quality validation
   - Verify performance (runtime, data volume)
   - **Owner:** Development Team

5. **API Integration Testing**
   - Test API authentication and authorization
   - Measure API response times and rate limits
   - Implement caching and fallback logic
   - **Owner:** Development Team

6. **Dashboard Prototype**
   - Build KPI dashboard prototype using ETL data
   - Test dashboard performance with production data volumes
   - Gather user feedback on data presentation
   - **Owner:** Frontend Team / UX Designer

---

## Approval and Sign-off

| Role | Name | Status | Date | Comments |
|------|------|--------|------|----------|
| Lead Architect | Wilson C W TAI | Pending | - | Architecture review required |
| Technical Specialist | Amardeep Swami | Pending | - | Technical validation required |
| Clearwater Vendor | [TBD] | Pending | - | API access and documentation required |
| Sponsor | Edgar Gehringer | Pending | - | Business approval required |

---

## References

- Clearwater Analytics API Documentation (to be obtained)
- HSBC Client Portal - BRD MVP (client-portal-mvp.md)
- Integration Architecture Overview (to be created)
- Data Quality Framework (to be created)

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-23 | Technical Team | Initial functional requirement with use cases, integration method, and open questions |

---

**END OF DOCUMENT**
