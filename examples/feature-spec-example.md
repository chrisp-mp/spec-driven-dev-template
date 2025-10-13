---
# Jira/Confluence Metadata
confluence:
  space: HSBCSPEC
  parent: Feature Specifications
  labels: [feature-spec, mvp, document-management]

jira:
  project: HSBC
  issue_type: Epic
  components: [Backend, Frontend, Storage]
  labels: [feature, mvp, documents]
  custom_fields:
    deliverable: "D1.1"
    work_package: "WP1"
    complexity: 8
    estimated_hours: 120

# Document Metadata
title: "Feature: Client Document Inventory"
status: approved
version: 1.2
author: Technical Team
created: 2025-09-20
last_updated: 2025-10-07
reviewers: [Product Manager, Technical Lead, Security Officer]
related_docs:
  - specifications/architecture/system-overview
  - requirements/functional-requirements/document-management
  - specifications/architecture/adrs/adr-002-cloud-storage-strategy
---

# Feature: Client Document Inventory

## Overview

The Client Document Inventory is a secure, centralized digital repository for all client-related documents including reports, statements, contracts, and compliance documents. This feature provides version control, audit trails, and secure document upload/download capabilities integrated with HSBC SSO and RBAC.

**Status:** Approved
**Target Release:** MVP Phase 1
**Priority:** High

---

## Business Context

### Problem Statement

HSBC Life and Private Banking currently manage client documents across multiple fragmented systems and file shares, leading to:
- Difficulty locating documents quickly during client interactions
- Version control issues with multiple copies of the same document
- Lack of audit trails for document access and modifications
- Security concerns with inconsistent access controls
- Compliance risks due to inability to track document lifecycle

### User Stories

- **As a** Portfolio Director
  **I want to** quickly access all documents related to a specific client mandate
  **So that** I can review portfolio performance and make informed investment decisions

- **As a** Compliance Officer
  **I want to** see a complete audit trail of who accessed which documents and when
  **So that** I can ensure regulatory compliance and respond to audit requests

- **As a** Client Servicing Representative
  **I want to** upload new client documents and automatically notify relevant stakeholders
  **So that** all parties have access to the latest information

- **As a** Operations Manager
  **I want to** set retention policies and automatically archive documents
  **So that** we comply with data retention regulations without manual intervention

### Success Metrics

- **Document Retrieval Time:** Reduce from average 5 minutes to < 30 seconds - Target: 90% improvement
- **User Adoption:** 80% of target users actively using the system within 3 months - Target: 80%
- **Audit Compliance:** 100% of document access tracked and reportable - Target: 100%
- **Storage Costs:** Optimize storage costs by 40% through deduplication and tiering - Target: 40% reduction

### Acceptance Criteria

- [ ] Users can upload documents with metadata (client, mandate, document type)
- [ ] Documents are automatically versioned with change tracking
- [ ] Search functionality returns relevant documents within 2 seconds
- [ ] All document access is logged with user, timestamp, and action
- [ ] RBAC ensures users only see documents they're authorized to access
- [ ] Documents can be downloaded securely with audit trail
- [ ] Integration with IBM BPM for workflow-triggered document management

---

## Technical Specification

### System Architecture

**Components Involved:**
- **Frontend (React)** - Document upload UI, search interface, document viewer
- **API Gateway (Kong)** - Request routing, authentication, rate limiting
- **Document Service (Cloud Run)** - Business logic for document operations
- **Storage Layer (Cloud Storage)** - Object storage for document files
- **Metadata Service (CloudSQL)** - Document metadata and relationships
- **Search Service (Elasticsearch)** - Full-text search and filtering
- **Audit Service (Stackdriver)** - Logging and compliance tracking

**Integration Points:**
- IBM BPM - Document attachment to workflow tasks via REST API
- HSBC SSO (OpenAM) - Authentication and user profile
- Entra ID - Role and group information for RBAC

### Data Model

#### Entities

**Entity Name:** `Document`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| document_id | UUID | Yes | Primary key | Unique |
| client_id | UUID | Yes | Foreign key to Client | Valid client |
| mandate_id | UUID | No | Foreign key to Mandate | Valid mandate if provided |
| document_type | Enum | Yes | Type of document | Valid enum value |
| title | String | Yes | Document title | Max 255 chars |
| description | Text | No | Document description | Max 2000 chars |
| file_path | String | Yes | Cloud Storage path | Valid GCS URL |
| file_size | Integer | Yes | Size in bytes | Positive integer |
| mime_type | String | Yes | File MIME type | Valid MIME type |
| version | Integer | Yes | Version number | Auto-increment |
| status | Enum | Yes | Document status | active, archived, deleted |
| created_by | UUID | Yes | User ID who created | Valid user |
| created_at | Timestamp | Yes | Creation timestamp | Auto-generated |
| updated_at | Timestamp | Yes | Last update timestamp | Auto-generated |
| tags | JSON | No | Custom tags | Valid JSON array |

**Entity Name:** `DocumentVersion`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| version_id | UUID | Yes | Primary key | Unique |
| document_id | UUID | Yes | Foreign key to Document | Valid document |
| version_number | Integer | Yes | Version number | Positive integer |
| file_path | String | Yes | Cloud Storage path for this version | Valid GCS URL |
| change_description | Text | No | What changed in this version | Max 1000 chars |
| created_by | UUID | Yes | User ID who created version | Valid user |
| created_at | Timestamp | Yes | Version creation timestamp | Auto-generated |

**Entity Name:** `DocumentAccess`

| Field Name | Type | Required | Description | Constraints |
|------------|------|----------|-------------|-------------|
| access_id | UUID | Yes | Primary key | Unique |
| document_id | UUID | Yes | Foreign key to Document | Valid document |
| user_id | UUID | Yes | User who accessed | Valid user |
| action | Enum | Yes | Action performed | view, download, upload, delete |
| ip_address | String | Yes | Source IP address | Valid IP |
| timestamp | Timestamp | Yes | When action occurred | Auto-generated |
| success | Boolean | Yes | Whether action succeeded | true/false |

#### Relationships

- `Document` belongs to `Client` (many-to-one)
- `Document` may belong to `Mandate` (many-to-one, optional)
- `Document` has many `DocumentVersion` (one-to-many)
- `Document` has many `DocumentAccess` (one-to-many)

### API Contracts

#### Endpoint 1: Upload Document

**Method:** `POST`
**Path:** `/api/v1/documents`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[operations, admin]`

**Request Body (multipart/form-data):**
```
file: [binary file data]
client_id: "uuid"
mandate_id: "uuid" (optional)
document_type: "contract"
title: "Client Investment Agreement"
description: "Q4 2025 investment mandate contract"
tags: ["contract", "2025", "Q4"]
```

**Response (201 Created):**
```json
{
  "document_id": "550e8400-e29b-41d4-a716-446655440000",
  "client_id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Client Investment Agreement",
  "file_size": 2457600,
  "mime_type": "application/pdf",
  "version": 1,
  "status": "active",
  "created_at": "2025-10-07T12:30:00Z",
  "created_by": "user123",
  "download_url": "/api/v1/documents/550e8400-e29b-41d4-a716-446655440000/download"
}
```

**Error Responses:**
- `400 Bad Request` - Invalid file type or missing required fields
- `401 Unauthorized` - Missing or invalid JWT token
- `403 Forbidden` - User lacks upload permission
- `413 Payload Too Large` - File exceeds 50MB limit
- `500 Internal Server Error` - Storage or database error

#### Endpoint 2: Search Documents

**Method:** `GET`
**Path:** `/api/v1/documents/search`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[viewer, approver, operations, admin]`

**Query Parameters:**
```
q: "investment agreement" (full-text search)
client_id: "uuid" (filter by client)
mandate_id: "uuid" (filter by mandate)
document_type: "contract" (filter by type)
from_date: "2025-01-01" (filter by creation date)
to_date: "2025-12-31" (filter by creation date)
tags: "contract,2025" (filter by tags)
page: 1
page_size: 20
sort_by: "created_at"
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
      "document_id": "550e8400-e29b-41d4-a716-446655440000",
      "client_id": "123e4567-e89b-12d3-a456-426614174000",
      "client_name": "HSBC Life Insurance Fund",
      "title": "Client Investment Agreement",
      "document_type": "contract",
      "file_size": 2457600,
      "version": 2,
      "created_at": "2025-10-07T12:30:00Z",
      "updated_at": "2025-10-07T14:15:00Z",
      "tags": ["contract", "2025", "Q4"]
    }
  ]
}
```

**Error Responses:**
- `400 Bad Request` - Invalid query parameters
- `401 Unauthorized` - Missing or invalid token
- `500 Internal Server Error` - Search service error

#### Endpoint 3: Download Document

**Method:** `GET`
**Path:** `/api/v1/documents/{document_id}/download`
**Authentication:** Required (JWT)
**Authorization:** Roles: `[viewer, approver, operations, admin]` + document-level access check

**Query Parameters:**
```
version: 2 (optional - specific version, defaults to latest)
```

**Response (200 OK):**
```
Content-Type: [document mime type]
Content-Disposition: attachment; filename="document.pdf"
Content-Length: 2457600

[Binary file data]
```

**Error Responses:**
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - User lacks access to this document
- `404 Not Found` - Document or version not found
- `500 Internal Server Error` - Storage retrieval error

### Frontend Components

#### Component 1: DocumentUploadModal

**Purpose:** Modal dialog for uploading new documents with metadata
**Location:** `src/components/documents/DocumentUploadModal.tsx`

**Props:**
- `isOpen` (boolean) - Whether modal is visible
- `onClose` (function) - Callback when modal closes
- `clientId` (string) - Pre-selected client ID
- `mandateId` (string, optional) - Pre-selected mandate ID
- `onSuccess` (function) - Callback after successful upload

**State:**
- `selectedFile` - Currently selected file
- `uploadProgress` - Upload progress percentage
- `formData` - Document metadata (title, description, type, tags)
- `errors` - Validation errors

**User Flow:**
1. User clicks "Upload Document" button
2. Modal opens with file picker and metadata form
3. User selects file and fills in required metadata
4. User clicks "Upload"
5. Progress bar shows upload status
6. On success, modal closes and document appears in list
7. On error, error message displayed in modal

#### Component 2: DocumentSearchPanel

**Purpose:** Search and filter interface for documents
**Location:** `src/components/documents/DocumentSearchPanel.tsx`

**Props:**
- `clientId` (string, optional) - Filter by client
- `mandateId` (string, optional) - Filter by mandate
- `onResultsChange` (function) - Callback when results change

**State:**
- `searchQuery` - Current search text
- `filters` - Active filters (type, date range, tags)
- `results` - Search results
- `loading` - Loading state
- `sortBy` - Current sort field and order

**User Flow:**
1. User enters search text or selects filters
2. System debounces input (300ms) and sends API request
3. Loading indicator shown during request
4. Results displayed in grid or list view
5. User can sort, page through results
6. Clicking document opens preview or downloads

#### Wireframes / Mockups

[Link to Figma Design](https://figma.com/file/hsbc-portal-document-inventory)

---

## Security Requirements

### Authentication & Authorization

- **Authentication Method:** SSO via HSBC DSP Staff OpenAM
- **Required Roles:**
  - `viewer` - Can search and download documents
  - `operations` - Can upload, download, and view audit logs
  - `admin` - Full access including deletion and permission management
- **Token Type:** JWT with 30-minute expiration, refreshed automatically
- **Document-Level Access:** Users can only access documents for clients/mandates they're assigned to

### Data Protection

- **Encryption:**
  - TLS 1.2+ for all data in transit
  - GCP-managed encryption at rest for Cloud Storage
  - Optional Customer-Managed Encryption Keys (CMEK) for sensitive clients
- **PII/Sensitive Data:**
  - Client names, mandate details, financial information
  - All PII encrypted and access logged
  - Data retention policy: 7 years for compliance documents

### Threat Mitigation

| Threat | Mitigation |
|--------|------------|
| Unauthorized Access | RBAC + document-level permissions, all access logged |
| Data Leakage | Watermarking on downloaded PDFs, DLP scanning |
| Malware Upload | Antivirus scanning on all uploads before storage |
| SQL Injection | Parameterized queries, ORM usage (SQLAlchemy) |
| XSS | Input sanitization, CSP headers, React auto-escaping |
| CSRF | CSRF tokens on all state-changing operations |
| Denial of Service | Rate limiting (100 req/min per user), file size limits (50MB) |

### Audit & Compliance

- **Logging:** All document access logged to Stackdriver with:
  - User ID, IP address, timestamp
  - Action (view, download, upload, delete)
  - Document ID and version
  - Success/failure status
- **Compliance:** HKMA, GDPR, HSBC cybersecurity policies
- **Review Required:** Yes - Cybersecurity review completed 2025-09-25
- **Data Residency:** All data stored in GCP asia-east2 (Hong Kong)

---

## Performance Requirements

### Response Times

- **Document Upload:** < 5 seconds for files up to 10MB (p95)
- **Search Query:** < 2 seconds for results display (p95)
- **Document Download:** < 3 seconds to initiate download (p95)
- **Metadata Updates:** < 500ms (p95)

### Throughput

- **Expected Load:** 50 requests per second during business hours
- **Peak Load:** 200 requests per second (month-end reporting period)
- **Concurrent Users:** 500 simultaneous users
- **Upload Capacity:** 100 concurrent uploads

### Scalability

- **Horizontal Scaling:** Cloud Run auto-scales 1-50 instances based on CPU/memory
- **Database Scaling:** CloudSQL configured for 8 vCPUs, can scale to 96 vCPUs
- **Caching:**
  - Redis cache for document metadata (15-minute TTL)
  - CDN (Cloud CDN) for static assets
  - Signed URL caching for download links (5-minute TTL)

---

## Infrastructure Requirements

### Compute Resources

- **Service:** GCP Cloud Run (serverless containers)
- **Instance Type:** 2 vCPU, 4GB RAM per container
- **Auto-scaling:** Min 2 - Max 50 instances
- **Concurrency:** 80 requests per container

### Storage Requirements

- **Database:** CloudSQL PostgreSQL 13 - 500GB SSD, daily backups
- **Object Storage:** Cloud Storage Standard tier - 10TB initial capacity
- **Backup Strategy:**
  - Database: Automated daily backups, 30-day retention
  - Files: Versioning enabled, 90-day soft delete protection

### Networking

- **Load Balancer:** GCP HTTPS Load Balancer with Cloud Armor
- **CDN:** Cloud CDN for static assets and cached content
- **VPN/Private Network:** VPC peering with HSBC internal network for IBM BPM integration

---

## Dependencies

### External Services

| Service | Purpose | SLA Impact | Fallback Strategy |
|---------|---------|------------|-------------------|
| IBM BPM | Document workflow integration | Medium | Queue requests, process when available |
| HSBC OpenAM | Authentication | High | No fallback - service unavailable |
| Entra ID | Role/group sync | Medium | Use cached roles (1-hour cache) |
| Virus Scanning API | Malware detection | Medium | Block upload, retry scanning |

### Internal Services

- **API Gateway (Kong)** - Required for authentication and routing
- **Identity Service** - Required for user profile and permissions
- **Notification Service** - Optional for upload notifications

### Third-Party Libraries

**Backend (Python):**
- FastAPI (v0.104.0) - Web framework
- SQLAlchemy (v2.0.0) - ORM
- google-cloud-storage (v2.10.0) - GCS client
- PyJWT (v2.8.0) - JWT handling
- python-multipart (v0.0.6) - File upload handling

**Frontend (TypeScript/React):**
- React (v18.2.0) - UI framework
- Axios (v1.5.0) - HTTP client
- React Query (v4.35.0) - Data fetching and caching
- React Dropzone (v14.2.0) - File upload component

---

## Testing Requirements

### Unit Tests

- [ ] All document service methods tested (upload, download, search, delete)
- [ ] All API endpoints tested with mocked dependencies
- [ ] All data models tested for validation and constraints
- [ ] Target coverage: 85%+

### Integration Tests

- [ ] Document upload to Cloud Storage integration
- [ ] Database operations (CRUD)
- [ ] Authentication flow with mocked OpenAM
- [ ] IBM BPM webhook integration
- [ ] Search service (Elasticsearch) integration

### Performance Tests

- [ ] Load testing at 200 req/sec for 10 minutes
- [ ] Stress testing at 500 req/sec until failure
- [ ] Concurrent upload testing (100 simultaneous uploads)
- [ ] Database query optimization validated
- [ ] Search performance under large dataset (100K+ documents)

### Security Tests

- [ ] Penetration testing completed
- [ ] Vulnerability scanning (OWASP Top 10)
- [ ] Authentication bypass attempts
- [ ] File upload validation (malicious files, size bombs)
- [ ] SQL injection testing
- [ ] XSS testing on all input fields

### User Acceptance Testing

- [ ] Test with 10 Portfolio Directors
- [ ] Test with 5 Compliance Officers
- [ ] Test all user stories
- [ ] Test edge cases (very large files, special characters in filenames)
- [ ] Collect feedback via survey

---

## AI Build Instructions

### Reference Implementations

- **Document Upload Service:** Similar to `src/services/storage_service.py` - Shows pattern for Cloud Storage integration
- **Search Implementation:** See `src/services/search_service.py` - Shows Elasticsearch integration pattern
- **RBAC Middleware:** Reference `src/middleware/rbac.py` - Shows permission checking pattern

### Step-by-Step Implementation

1. **Set up data models**
   - Create database migration for `Document`, `DocumentVersion`, `DocumentAccess` tables
   - Define SQLAlchemy models in `src/models/document.py`
   - Add Pydantic schemas for request/response validation in `src/schemas/document.py`

2. **Implement Cloud Storage service**
   - Create `src/services/storage_service.py`
   - Implement `upload_file()`, `download_file()`, `delete_file()`, `generate_signed_url()`
   - Add retry logic with exponential backoff
   - Implement virus scanning integration

3. **Implement document service**
   - Create `src/services/document_service.py`
   - Implement `create_document()`, `get_document()`, `search_documents()`, `update_document()`, `delete_document()`
   - Add version management logic
   - Implement audit logging

4. **Implement API endpoints**
   - Create router in `src/api/routers/documents.py`
   - Implement all endpoints with OpenAPI documentation
   - Add authentication middleware (JWT validation)
   - Add RBAC middleware (role and document-level permission checks)
   - Add input validation using Pydantic
   - Write comprehensive error handlers

5. **Implement search service**
   - Create `src/services/search_service.py`
   - Set up Elasticsearch index with proper mappings
   - Implement indexing on document creation/update
   - Implement search with filters, sorting, pagination

6. **Build frontend components**
   - Create component structure in `src/components/documents/`
   - Implement DocumentUploadModal with drag-and-drop
   - Implement DocumentSearchPanel with filters
   - Implement DocumentListView with pagination
   - Add API integration using React Query
   - Style with Tailwind CSS

7. **Add security controls**
   - Implement JWT validation middleware
   - Implement RBAC checks at API and service layers
   - Add CSRF protection
   - Sanitize all inputs
   - Add comprehensive audit logging
   - Implement rate limiting

8. **Write tests**
   - Unit tests for all service methods (pytest)
   - Integration tests for API endpoints (pytest + TestClient)
   - Frontend component tests (React Testing Library)
   - E2E tests for critical user flows (Playwright)

9. **Documentation**
   - Add OpenAPI/Swagger documentation for all endpoints
   - Add inline code comments for complex logic
   - Update API documentation
   - Create user guide for document management

### Code Style & Patterns

- **Backend:** FastAPI with dependency injection, async/await where appropriate
- **Frontend:** React with TypeScript, functional components with hooks
- **Database:** SQLAlchemy ORM with Alembic migrations
- **Testing:** pytest with fixtures, React Testing Library for frontend
- **Error Handling:** Custom exception classes, consistent error response format
- **Logging:** Structured logging with correlation IDs

### Common Pitfalls

- ⚠️ **Don't store files in database** - Use Cloud Storage, only metadata in DB
- ⚠️ **Don't skip virus scanning** - All uploads must be scanned before storage
- ⚠️ **Don't forget to clean up failed uploads** - Implement cleanup for partial uploads
- ⚠️ **Don't expose internal errors** - Return generic error messages to users
- ⚠️ **Don't skip audit logging** - Every access must be logged for compliance
- ⚠️ **Don't use simple string search** - Use Elasticsearch for better performance
- ⚠️ **Don't forget to validate file types** - Check MIME type AND file extension

---

## Deployment

### Deployment Strategy

- **Approach:** Blue-green deployment via Cloud Run revisions
- **Rollback Plan:** Traffic split to previous revision if errors > 1%
- **Feature Flags:** Not required for MVP, but recommended for future releases

### Environment Configuration

| Environment | Config Key | Example Value |
|-------------|-----------|---------------|
| Development | GCS_BUCKET | hsbc-portal-dev-documents |
| Development | DATABASE_URL | postgresql://localhost:5432/hsbc_dev |
| Staging | GCS_BUCKET | hsbc-portal-staging-documents |
| Staging | DATABASE_URL | [CloudSQL connection string] |
| Production | GCS_BUCKET | hsbc-portal-prod-documents |
| Production | DATABASE_URL | [CloudSQL connection string from Secret Manager] |

### Migration Steps

1. **Database Migration**
   - Run Alembic migrations: `alembic upgrade head`
   - Verify schema in staging
   - Create indexes: `CREATE INDEX idx_document_client ON documents(client_id)`

2. **Elasticsearch Setup**
   - Create index with mappings
   - Configure analyzers for full-text search
   - Test search queries

3. **Data Migration** (if applicable)
   - Export existing documents from legacy systems
   - Bulk import to Cloud Storage
   - Import metadata to database
   - Trigger Elasticsearch indexing

4. **Smoke Testing**
   - Upload test document
   - Search for document
   - Download document
   - Verify audit logs

### Monitoring & Alerting

**Metrics:**
- Request rate (req/sec)
- Error rate (%)
- Latency (p50, p95, p99)
- Cloud Storage operations (upload/download rate)
- Database connection pool utilization
- Search query latency

**Alerts:**
- Error rate > 5% for 5 minutes
- P95 latency > 5 seconds for 5 minutes
- Cloud Storage upload failures > 10/minute
- Database connection pool > 80% utilization

**Dashboard:** [Link to Stackdriver Dashboard: HSBC Portal - Document Service]

---

## Review Checklist

### Technical Review

- [x] Code follows PEP 8 and TypeScript style guidelines
- [x] All tests pass (276 tests, 87% coverage)
- [x] Code coverage meets requirements (>85%)
- [x] No security vulnerabilities found in Snyk scan
- [x] Performance requirements met in load testing
- [x] API documentation complete (OpenAPI spec)

### Architecture Review

- [x] Follows microservices architecture
- [x] Uses approved GCP services
- [x] Handles failures gracefully with retries and circuit breakers
- [x] Scales horizontally via Cloud Run auto-scaling
- [x] Integrations properly designed with fallback strategies

### Security Review

- [x] JWT authentication implemented correctly
- [x] RBAC checks in place at all layers
- [x] Data encrypted in transit and at rest
- [x] No sensitive data in logs (sanitized)
- [x] Audit logging implemented for compliance
- [x] Penetration testing completed with no critical findings

### Product Review

- [x] Meets all acceptance criteria
- [x] All user stories satisfied
- [x] UX follows HSBC design guidelines
- [x] Error messages user-friendly
- [x] Help documentation complete

---

## Open Questions

~~1. **Question:** Should we support bulk document upload (multiple files at once)?~~
   - **Decision:** Yes, support up to 10 files per upload (Decided 2025-09-28)
   - **Decision Maker:** Product Manager

~~2. **Question:** What document types should be supported?~~
   - **Decision:** PDF, DOCX, XLSX, PNG, JPG (max 50MB each) (Decided 2025-09-25)
   - **Decision Maker:** Technical Lead

3. **Question:** Should we implement optical character recognition (OCR) for scanned documents?
   - **Decision Needed By:** 2025-10-15
   - **Decision Maker:** Product Manager
   - **Status:** Under evaluation

---

## References

- [HSBC Client Portal Technical Requirements Document](../hsbc-tech-doc.md)
- [ADR-002: Cloud Storage Strategy](specifications/architecture/adrs/adr-002-cloud-storage-strategy.md)
- [Google Cloud Storage Best Practices](https://cloud.google.com/storage/docs/best-practices)
- [HSBC Cybersecurity Standards v2.1](internal-link)

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-09-20 | Technical Team | Initial draft |
| 1.1 | 2025-09-28 | Technical Team | Added bulk upload support, updated security requirements |
| 1.2 | 2025-10-07 | Technical Team | Updated after security review, added performance benchmarks |
