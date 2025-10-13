---
# Jira/Confluence Metadata
confluence:
  space: HSBCSPEC
  parent: Feature Specifications
  labels: [feature-spec, mvp, dashboard, workflow]

jira:
  project: HSBC
  issue_type: Epic
  components: [Frontend, Backend, Integration]
  labels: [feature, mvp, dashboard]
  custom_fields:
    deliverable: "D1.2"
    work_package: "WP2"
    complexity: 6
    estimated_hours: 96

# Document Metadata
title: "Feature: Mandate Onboarding Dashboard"
status: approved
version: 1.0
author: Product Team
created: 2025-09-22
last_updated: 2025-10-07
reviewers: [Product Manager, Technical Lead, Operations Manager]
related_docs:
  - specifications/architecture/system-overview
  - requirements/functional-requirements/mandate-onboarding
  - specifications/features/client-document-inventory
---

# Feature: Mandate Onboarding Dashboard

## Overview

A dynamic dashboard that provides real-time visibility into new client mandate onboarding processes, integrated with AMG Appian workflows. The dashboard displays workflow status, task completions, bottlenecks, and allows users to drill down into mandate details and take action on pending tasks.

**Status:** Approved
**Target Release:** MVP Phase 1
**Priority:** High

---

## Business Context

### Problem Statement

Currently, mandate onboarding involves multiple stakeholders across different teams, but there's no centralized visibility into:
- Which mandates are in progress
- Current stage of each mandate
- Tasks assigned to which team members
- Bottlenecks or overdue items
- Overall onboarding cycle time

This lack of visibility leads to:
- Mandates falling through the cracks
- Delayed client communications
- Difficulty prioritizing work
- No early warning of potential delays
- Manual status updates via email/meetings

### User Stories

- **As an** Operations Manager
  **I want to** see all active mandate onboarding workflows at a glance
  **So that** I can identify bottlenecks and ensure timely completion

- **As a** Client Servicing Representative
  **I want to** track the status of my client's mandate onboarding
  **So that** I can proactively communicate progress to the client

- **As a** Portfolio Director
  **I want to** see when new mandates are ready for activation
  **So that** I can begin investment activities as soon as possible

- **As a** Compliance Officer
  **I want to** ensure all compliance checks are completed before mandate approval
  **So that** we meet regulatory requirements

### Success Metrics

- **Onboarding Visibility:** 100% of active mandates visible in dashboard
- **Status Accuracy:** Real-time sync with Appian (< 5 minute lag)
- **User Adoption:** 80% of operations team using dashboard daily
- **Cycle Time Reduction:** 20% reduction in average onboarding time
- **Proactive Issue Detection:** 90% of bottlenecks identified before becoming critical

### Acceptance Criteria

- [ ] Display all active mandate onboarding workflows
- [ ] Show workflow stage and completion percentage
- [ ] Real-time status updates from Appian (via webhook)
- [ ] 15-minute polling fallback if webhook fails
- [ ] Alert indicators for overdue tasks
- [ ] Drill-down to detailed task view
- [ ] Filter by client, status, assigned user
- [ ] Search by mandate name or ID
- [ ] Dashboard loads in < 3 seconds

---

## Technical Specification

### System Architecture

**Components Involved:**
- **Frontend (React)** - Dashboard UI, real-time updates, filters
- **Backend API (Cloud Run)** - Workflow aggregation and caching
- **Appian Integration Service (Cloud Run)** - Webhook receiver and API client
- **Cache Layer (Redis)** - Workflow status cache
- **Database (CloudSQL)** - Workflow state persistence
- **Notification Service (Cloud Pub/Sub)** - Real-time push to frontend

**Integration Points:**
- AMG Appian - Primary workflow system (REST API + webhooks)
- WebSocket/SSE - Real-time updates to frontend
- Notification Service - Alerts for overdue tasks

**Data Flow:**
```
Appian Workflow Change
  ↓
Webhook → Appian Integration Service
  ↓
Update Database + Cache
  ↓
Publish to Pub/Sub
  ↓
WebSocket Server → Frontend
  ↓
Dashboard Updates (real-time)

Fallback Polling:
  ↓
Scheduled Job (every 15 min)
  ↓
Appian API → Get All Active Workflows
  ↓
Sync to Database + Cache
```

### Data Model

#### Entities

**Entity Name:** `MandateOnboarding`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| onboarding_id | UUID | Yes | Primary key | Unique |
| mandate_id | UUID | Yes | Foreign key to Mandate | Valid mandate |
| client_id | UUID | Yes | Foreign key to Client | Valid client |
| mandate_name | String | Yes | Mandate display name | Max 255 chars |
| appian_workflow_id | String | Yes | Appian workflow ID | Unique |
| current_stage | String | Yes | Current workflow stage | Max 100 chars |
| status | Enum | Yes | Overall status | not_started, in_progress, pending_approval, approved, rejected |
| completion_percentage | Integer | Yes | Progress (0-100) | 0-100 |
| total_tasks | Integer | Yes | Total tasks in workflow | Positive integer |
| completed_tasks | Integer | Yes | Completed tasks | >= 0 |
| overdue_tasks | Integer | Yes | Number of overdue tasks | >= 0 |
| assigned_to | UUID | No | Primary responsible user | Valid user |
| priority | Enum | Yes | Mandate priority | low, medium, high, urgent |
| start_date | Date | Yes | Workflow start date | Not in future |
| target_completion_date | Date | No | Expected completion | After start date |
| actual_completion_date | Date | No | When actually completed | After start date |
| last_updated | Timestamp | Yes | Last status change | Auto-updated |
| created_at | Timestamp | Yes | Record creation | Auto-generated |

**Entity Name:** `WorkflowTask`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| task_id | UUID | Yes | Primary key | Unique |
| onboarding_id | UUID | Yes | Foreign key to MandateOnboarding | Valid onboarding |
| appian_task_id | String | Yes | Appian task ID | Max 100 chars |
| task_name | String | Yes | Task display name | Max 255 chars |
| task_description | Text | No | Task description | Max 2000 chars |
| task_type | String | Yes | Type of task | Max 100 chars |
| status | Enum | Yes | Task status | pending, in_progress, completed, rejected, cancelled |
| assigned_to | UUID | No | User assigned to task | Valid user |
| due_date | Timestamp | No | Task due date | In future or null |
| completed_at | Timestamp | No | When task completed | After creation |
| is_overdue | Boolean | Yes | Is task overdue | Computed |
| stage_order | Integer | Yes | Task order in workflow | Positive integer |
| created_at | Timestamp | Yes | Task creation | Auto-generated |
| updated_at | Timestamp | Yes | Last update | Auto-updated |

**Entity Name:** `WorkflowEvent`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| event_id | UUID | Yes | Primary key | Unique |
| onboarding_id | UUID | Yes | Foreign key to MandateOnboarding | Valid onboarding |
| event_type | Enum | Yes | Type of event | status_change, task_completed, task_assigned, milestone_reached, etc. |
| event_data | JSONB | Yes | Event details | Valid JSON |
| user_id | UUID | No | User who triggered | Valid user or null (system) |
| timestamp | Timestamp | Yes | Event time | Auto-generated |

#### Relationships

- `MandateOnboarding` belongs to `Client` (many-to-one)
- `MandateOnboarding` belongs to `Mandate` (one-to-one)
- `MandateOnboarding` has many `WorkflowTask` (one-to-many)
- `MandateOnboarding` has many `WorkflowEvent` (one-to-many)
- `WorkflowTask` assigned to `User` (many-to-one, optional)

### API Contracts

#### Endpoint 1: Get All Active Onboardings

**Method:** `GET`
**Path:** `/api/v1/onboarding/active`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[viewer, approver, operations, admin]`

**Query Parameters:**
```
status: "in_progress" (filter by status)
client_id: "uuid" (filter by client)
assigned_to: "uuid" (filter by assigned user)
priority: "high" (filter by priority)
overdue_only: true (only show overdue mandates)
page: 1
page_size: 20
sort_by: "start_date"
sort_order: "desc"
```

**Response (200 OK):**
```json
{
  "total": 45,
  "page": 1,
  "page_size": 20,
  "results": [
    {
      "onboarding_id": "550e8400-e29b-41d4-a716-446655440000",
      "mandate_id": "mandate-uuid",
      "mandate_name": "HSBC Life Fund Q4 2025",
      "client_id": "client-uuid",
      "client_name": "HSBC Life Insurance",
      "appian_workflow_id": "APP-WF-12345",
      "current_stage": "Compliance Review",
      "status": "in_progress",
      "completion_percentage": 65,
      "total_tasks": 12,
      "completed_tasks": 8,
      "overdue_tasks": 1,
      "assigned_to": {
        "user_id": "user-uuid",
        "display_name": "John Doe"
      },
      "priority": "high",
      "start_date": "2025-10-01",
      "target_completion_date": "2025-10-15",
      "days_in_progress": 6,
      "is_at_risk": false,
      "last_updated": "2025-10-07T10:30:00Z"
    }
  ],
  "summary": {
    "total_active": 45,
    "in_progress": 32,
    "pending_approval": 8,
    "overdue": 5,
    "avg_completion_percentage": 58
  }
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid or expired token
- `500 Internal Server Error` - Database error

#### Endpoint 2: Get Onboarding Details

**Method:** `GET`
**Path:** `/api/v1/onboarding/{onboarding_id}`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[viewer, approver, operations, admin]` + client access check

**Path Parameters:**
```
onboarding_id: "550e8400-e29b-41d4-a716-446655440000"
```

**Response (200 OK):**
```json
{
  "onboarding_id": "550e8400-e29b-41d4-a716-446655440000",
  "mandate_id": "mandate-uuid",
  "mandate_name": "HSBC Life Fund Q4 2025",
  "client_id": "client-uuid",
  "client_name": "HSBC Life Insurance",
  "appian_workflow_id": "APP-WF-12345",
  "appian_workflow_url": "https://appian.hsbc.com/suite/tempo/records/item/...",
  "current_stage": "Compliance Review",
  "status": "in_progress",
  "completion_percentage": 65,
  "total_tasks": 12,
  "completed_tasks": 8,
  "overdue_tasks": 1,
  "assigned_to": {
    "user_id": "user-uuid",
    "display_name": "John Doe",
    "email": "john.doe@hsbc.com"
  },
  "priority": "high",
  "start_date": "2025-10-01",
  "target_completion_date": "2025-10-15",
  "actual_completion_date": null,
  "days_in_progress": 6,
  "is_at_risk": false,
  "created_at": "2025-10-01T09:00:00Z",
  "last_updated": "2025-10-07T10:30:00Z",
  "tasks": [
    {
      "task_id": "task-uuid-1",
      "task_name": "KYC Documentation Review",
      "task_description": "Review and verify client KYC documents",
      "task_type": "compliance",
      "status": "completed",
      "assigned_to": {
        "user_id": "user-uuid-2",
        "display_name": "Jane Smith"
      },
      "due_date": "2025-10-03T17:00:00Z",
      "completed_at": "2025-10-02T14:30:00Z",
      "is_overdue": false,
      "stage_order": 1
    },
    {
      "task_id": "task-uuid-2",
      "task_name": "Investment Guidelines Approval",
      "task_description": "Approve investment guidelines and restrictions",
      "task_type": "approval",
      "status": "in_progress",
      "assigned_to": {
        "user_id": "user-uuid-3",
        "display_name": "Bob Wilson"
      },
      "due_date": "2025-10-08T17:00:00Z",
      "completed_at": null,
      "is_overdue": false,
      "stage_order": 2
    }
  ],
  "recent_events": [
    {
      "event_type": "task_completed",
      "event_data": {
        "task_name": "KYC Documentation Review",
        "completed_by": "Jane Smith"
      },
      "timestamp": "2025-10-02T14:30:00Z"
    },
    {
      "event_type": "status_change",
      "event_data": {
        "from_status": "not_started",
        "to_status": "in_progress"
      },
      "timestamp": "2025-10-01T09:15:00Z"
    }
  ]
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid token
- `403 Forbidden` - User lacks access to this client
- `404 Not Found` - Onboarding not found
- `500 Internal Server Error` - Database error

#### Endpoint 3: Appian Webhook (Internal)

**Method:** `POST`
**Path:** `/api/v1/onboarding/webhook/appian`
**Authentication:** Required (API key from Appian)
**Authorization:** Service-to-service

**Request Body:**
```json
{
  "workflow_id": "APP-WF-12345",
  "event_type": "task_completed",
  "mandate_id": "mandate-uuid",
  "timestamp": "2025-10-07T10:30:00Z",
  "data": {
    "task_id": "APP-TASK-67890",
    "task_name": "KYC Documentation Review",
    "completed_by": "user-hsbc-id",
    "current_stage": "Compliance Review",
    "completion_percentage": 65,
    "total_tasks": 12,
    "completed_tasks": 8
  }
}
```

**Response (200 OK):**
```json
{
  "status": "received",
  "onboarding_id": "550e8400-e29b-41d4-a716-446655440000",
  "updated": true
}
```

**Side Effects:**
- Update database with new workflow status
- Update Redis cache
- Publish event to Pub/Sub for real-time updates
- Log webhook receipt

**Error Responses:**
- `401 Unauthorized` - Invalid API key
- `400 Bad Request` - Invalid webhook payload
- `500 Internal Server Error` - Update failed

#### Endpoint 4: Subscribe to Real-Time Updates

**Method:** `WebSocket`
**Path:** `/ws/onboarding/updates`
**Authentication:** Required (JWT in query param)
**Authorization:** Any authenticated user

**Connection:**
```
ws://api.portal.hsbc.com/ws/onboarding/updates?token=jwt...
```

**Subscription Message:**
```json
{
  "action": "subscribe",
  "filters": {
    "client_ids": ["client-uuid-1", "client-uuid-2"],
    "status": ["in_progress", "pending_approval"]
  }
}
```

**Update Message (Server → Client):**
```json
{
  "type": "onboarding_update",
  "onboarding_id": "550e8400-e29b-41d4-a716-446655440000",
  "changes": {
    "current_stage": "Compliance Review",
    "completion_percentage": 65,
    "completed_tasks": 8,
    "last_updated": "2025-10-07T10:30:00Z"
  }
}
```

### Frontend Components

#### Component 1: OnboardingDashboard

**Purpose:** Main dashboard view showing all active onboardings
**Location:** `src/pages/OnboardingDashboard.tsx`

**Props:** None

**State:**
- `onboardings` - List of onboarding records
- `filters` - Active filters (status, client, user)
- `loading` - Loading state
- `sortBy` - Current sort field
- `selectedOnboarding` - Currently selected for detail view

**User Flow:**
1. User navigates to Mandate Onboarding dashboard
2. Dashboard loads all active onboardings
3. Real-time updates via WebSocket show status changes
4. User can filter by status, client, assigned user
5. User can sort by priority, date, completion %
6. User clicks onboarding to see detail view
7. Detail view shows tasks, timeline, events

#### Component 2: OnboardingCard

**Purpose:** Card component showing onboarding summary
**Location:** `src/components/onboarding/OnboardingCard.tsx`

**Props:**
- `onboarding` (OnboardingData) - Onboarding data
- `onClick` (function) - Click handler

**Features:**
- Progress bar showing completion %
- Status badge (color-coded)
- Overdue indicator (red alert if overdue tasks)
- Current stage display
- Assigned user avatar
- Priority indicator
- Days in progress

#### Component 3: OnboardingDetailPanel

**Purpose:** Detailed view of onboarding workflow
**Location:** `src/components/onboarding/OnboardingDetailPanel.tsx`

**Props:**
- `onboardingId` (string) - Onboarding ID
- `onClose` (function) - Close handler

**Features:**
- Task list with status indicators
- Timeline of events
- Assigned users
- Link to Appian workflow
- Action buttons (if user has permissions)

#### Component 4: OverdueTaskAlert

**Purpose:** Alert component for overdue tasks
**Location:** `src/components/onboarding/OverdueTaskAlert.tsx`

**Props:**
- `overdueCount` (number) - Number of overdue tasks
- `onViewOverdue` (function) - Click handler

**Features:**
- Red alert banner
- Shows count of overdue mandates
- Click to filter to overdue only

### Wireframes / Mockups

[Link to Figma Design - Onboarding Dashboard](https://figma.com/file/hsbc-portal-onboarding)

---

## Security Requirements

### Authentication & Authorization

- **Authentication Method:** JWT via SSO
- **Required Roles:**
  - `viewer` - View onboardings for assigned clients
  - `operations` - View all, take action on tasks
  - `admin` - Full access including configuration
- **Client-Level Access:** Users only see onboardings for their assigned clients

### Data Protection

- **Encryption:** TLS 1.2+ for all communications
- **API Key Management:** Appian webhook API key stored in Secret Manager
- **WebSocket Security:** JWT validation on connection, auto-disconnect on token expiration

### Audit & Compliance

- **Logging:** All workflow status changes logged
- **Access Tracking:** User views of onboarding details logged
- **Compliance:** Onboarding audit trail retained for 7 years

---

## Performance Requirements

### Response Times

- **Dashboard Load:** < 3 seconds for initial load (p95)
- **API Queries:** < 500ms for list view (p95)
- **Detail View:** < 1 second to load (p95)
- **Real-time Updates:** < 1 second latency from Appian webhook

### Throughput

- **Concurrent Users:** 100 simultaneous dashboard users
- **Webhook Processing:** 50 webhooks per minute
- **Real-time Connections:** 100 concurrent WebSocket connections

### Scalability

- **Caching:**
  - Redis cache for onboarding list (5-minute TTL)
  - Individual onboarding cache (15-minute TTL)
  - Invalidate on webhook update
- **WebSocket Scaling:** Pub/Sub fan-out for multi-instance support

---

## Infrastructure Requirements

### Compute Resources

- **Dashboard API:** Cloud Run (1 vCPU, 2GB RAM, 2-10 instances)
- **Appian Integration:** Cloud Run (0.5 vCPU, 1GB RAM, 2-5 instances)
- **WebSocket Server:** Cloud Run (1 vCPU, 2GB RAM, 2-5 instances with sticky sessions)

### Storage Requirements

- **Database:** CloudSQL - Onboarding and task data (50GB)
- **Cache:** Redis (Memorystore) - 1GB for onboarding cache

---

## Dependencies

### External Services

| Service | Purpose | SLA Impact | Fallback Strategy |
|---------|---------|------------|-------------------|
| AMG Appian | Workflow data source | High | Show cached data with timestamp, poll every 15 min |
| Pub/Sub | Real-time event distribution | Medium | Graceful degradation to polling |

### Internal Services

- **Auth Service** - Required for JWT validation
- **Client Service** - Required for client information
- **User Service** - Required for user profile data

---

## Testing Requirements

### Unit Tests

- [ ] Onboarding data parsing and validation
- [ ] Filter and sort logic
- [ ] Webhook payload processing
- [ ] Real-time event handling
- [ ] Target coverage: 80%+

### Integration Tests

- [ ] Appian API integration (with mock)
- [ ] Webhook receipt and processing
- [ ] Database operations
- [ ] Cache invalidation
- [ ] WebSocket connection and updates

### Performance Tests

- [ ] Load testing: 100 concurrent dashboard users
- [ ] Webhook processing at 50/minute
- [ ] WebSocket connection stress test
- [ ] Cache performance validation

### User Acceptance Testing

- [ ] Test with real Appian workflows
- [ ] Validate real-time updates accuracy
- [ ] Test filtering and sorting
- [ ] Validate overdue detection
- [ ] Test on multiple devices

---

## AI Build Instructions

### Step-by-Step Implementation

1. **Create Appian integration service**
   - Implement REST API client for Appian
   - Create webhook receiver endpoint
   - Add API key validation
   - Implement polling fallback (cron job)

2. **Build data models and database**
   - Create tables: MandateOnboarding, WorkflowTask, WorkflowEvent
   - Add indexes on frequently queried fields
   - Create database migration

3. **Implement caching layer**
   - Redis cache for onboarding list
   - Cache invalidation on webhook
   - TTL management

4. **Build dashboard API endpoints**
   - GET /onboarding/active - with filters
   - GET /onboarding/{id} - detail view
   - POST /onboarding/webhook/appian - webhook receiver
   - Add pagination and sorting

5. **Implement WebSocket server**
   - WebSocket connection handler
   - JWT validation
   - Subscription management
   - Pub/Sub integration for updates

6. **Build frontend dashboard**
   - OnboardingDashboard page
   - OnboardingCard component
   - Filter and sort controls
   - Real-time update integration

7. **Add detail panel**
   - OnboardingDetailPanel component
   - Task list with status
   - Event timeline
   - Link to Appian

8. **Implement real-time updates**
   - WebSocket client in React
   - Auto-reconnect logic
   - Update state on messages
   - Show connection status

9. **Add monitoring and alerts**
   - Webhook receipt monitoring
   - Real-time update latency
   - Dashboard load time
   - Error rate tracking

### Common Pitfalls

- ⚠️ **Don't rely solely on webhooks** - Always have polling fallback
- ⚠️ **Don't forget cache invalidation** - Webhook must clear cache
- ⚠️ **Don't overload Appian API** - Rate limit polling requests
- ⚠️ **Don't block on webhook processing** - Process async
- ⚠️ **Don't forget WebSocket cleanup** - Close connections properly

---

## Deployment

### Deployment Strategy

- **Approach:** Blue-green with canary testing
- **Rollback Plan:** Revert if webhook processing fails
- **Feature Flags:** Real-time updates (can disable and use polling only)

### Monitoring & Alerting

**Metrics:**
- Dashboard load time
- Webhook receipt rate
- Webhook processing latency
- WebSocket connection count
- Cache hit rate
- Appian API response time

**Alerts:**
- Webhook failures > 5% for 5 minutes
- Dashboard load time > 5 seconds (p95)
- No webhooks received for 30 minutes
- WebSocket connection failures > 10%

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-10-07 | Product Team | Initial specification approved |
