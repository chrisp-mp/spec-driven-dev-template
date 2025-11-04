---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "05. Application (Logical) Architecture"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
---

# 5. APPLICATION (LOGICAL) ARCHITECTURE

**PDF Reference:** Section 5

## 5.1. Logical Application Architecture

**PDF Reference:** Section 5.1

### 5.1.1 MVP Architecture (🟢 Simplified)

**Recommendation:** Simplified Backend-for-Frontend (BFF) approach for MVP

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React 19.x) ⚠️                │
│  - Material-UI v7 components ⚠️                             │
│  - React Query for state management                         │
│  - Mock UI components for Appian workflows                  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
┌─────────────────────────────────────────────────────────────┐
│              Backend-for-Frontend (BFF) - Node.js           │
│  - Express 4.x REST API                                     │
│  - Authentication middleware (SSO pattern)                  │
│  - RBAC enforcement                                         │
│  - Session management                                       │
└───┬─────────────┬─────────────┬──────────────┬─────────────┘
    │             │             │              │
    ↓             ↓             ↓              ↓
┌─────────┐  ┌──────────┐  ┌────────────┐  ┌────────────────┐
│  Mock   │  │  Mock    │  │  Mock      │  │  Production    │
│Clearwater│  │ Appian  │  │  Seismic   │  │  SSO/RBAC      │
│   API   │  │   UI    │  │    API     │  │  (Okta/ADFS)   │
└─────────┘  └──────────┘  └────────────┘  └────────────────┘
     │              │              │               │
     ↓              ↓              ↓               ↓
┌──────────────────────────────────────────────────────────────┐
│         PostgreSQL 17.x ⚠️ (Application Database)            │
│  - User accounts and roles                                   │
│  - Mock portfolio/workflow/document data                     │
│  - Audit logs                                                │
└──────────────────────────────────────────────────────────────┘
```

**MVP Rationale:**
- Monolithic BFF acceptable for 20-30 users
- No need for Kong API Gateway with mock integrations
- Simpler deployment and debugging
- Faster development timeline
- Can scale to production with refactoring

### 5.1.2 Production Architecture (🔵 Microservices)

**PDF Detailed Diagrams:** See PDF Section 5.1 for complete architecture diagrams

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React 19.x) ⚠️                │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
┌─────────────────────────────────────────────────────────────┐
│              API Gateway (Kong 3.x)                         │
│  - Rate limiting, authentication, routing                   │
└───┬─────────────┬─────────────┬──────────────┬─────────────┘
    │             │             │              │
    ↓             ↓             ↓              ↓
┌──────────┐  ┌───────────┐  ┌────────────┐  ┌─────────────┐
│  Auth    │  │ Portfolio │  │ Document   │  │ Reporting   │
│ Service  │  │  Service  │  │  Service   │  │  Service    │
└────┬─────┘  └──────┬────┘  └──────┬─────┘  └──────┬──────┘
     │               │              │              │
     ↓               ↓              ↓              ↓
┌─────────┐  ┌──────────────┐  ┌─────────────┐  ┌──────────┐
│  HSBC   │  │  Clearwater  │  │  Seismic    │  │  Qlik    │
│   SSO   │  │  Analytics   │  │    CMS      │  │  Sense   │
└─────────┘  └──────────────┘  └─────────────┘  └──────────┘
```

**Production Rationale:**
- Supports 200+ concurrent users
- Microservices enable independent scaling
- Service-specific caching strategies
- Better fault isolation
- API Gateway for security, rate limiting, routing

**🔴 DECISION REQUIRED:** Approve simplified MVP architecture or build production from start?

**Recommendation:** Start with simplified BFF for MVP, refactor to microservices for production.

## 5.2. Application Technology (Toolbox) Viewpoint

**PDF Reference:** Section 5.2

### 5.2.1 Frontend Technology Stack

**🔴 HSBC RECOMMENDED VERSIONS:** Updated per Ronchy YUAN's feedback to avoid violations:
- React 19.x (18.x ended active support by 2024)
- Material-UI v7 (v5 no longer officially supported)
- PostgreSQL v17 (v15 reported as violation)

| Component | 🟡 BOTH MVP & Production | Version | Rationale | PDF Ref |
|-----------|-------------------------|---------|-----------|---------|
| **Framework** | React | 19.x ⚠️ | Component-based, HSBC familiarity; **Updated per HSBC recommendations** | 5.2.1.1 |
| **Language** | TypeScript | 5.x | Type safety, reduced runtime errors | 5.2.1.2 |
| **UI Library** | Material-UI (MUI) | 7.x ⚠️ | HSBC design system compatible; **Updated per HSBC recommendations** | 5.2.1.3 |
| **State Management** | React Query | 5.x | Server state, caching, auto-refetch | 5.2.1.4 |
| **Routing** | React Router | 6.x | Standard routing library | 5.2.1.5 |
| **Build Tool** | Vite | 5.x | Fast dev server, optimized builds | 5.2.1.6 |
| **HTTP Client** | Axios | 1.x | Interceptors for auth, error handling | 5.2.1.7 |
| **Form Management** | React Hook Form | 7.x | Performance, validation integration | 5.2.1.8 |
| **Validation** | Zod | 3.x | TypeScript-first schema validation | 5.2.1.9 |
| **Charts** | Chart.js / React-Chartjs-2 | Latest | For mock dashboards (if not Qlik) | 5.2.1.10 |
| **Date Handling** | date-fns | 3.x | Lightweight, tree-shakeable | 5.2.1.11 |

**🟢 MVP-Specific:**
- Mock UI components for Appian workflows (custom React)
- Embedded iframe for Qlik sandbox (Option B) or Chart.js (Option A)

**🔵 POST-MVP Additions:**
- Qlik Sense embedding framework (production)
- Real-time notifications (WebSocket client)
- Advanced charting (D3.js)

### 5.2.2 Backend Technology Stack

| Component | 🟡 BOTH MVP & Production | Version | Rationale | PDF Ref |
|-----------|-------------------------|---------|-----------|---------|
| **Runtime** | Node.js | 20.x LTS | Long-term support, HSBC standard | 5.2.2.1 |
| **Framework** | Express | 4.x | Mature, middleware ecosystem | 5.2.2.2 |
| **Language** | TypeScript | 5.x | Type safety across stack | 5.2.2.3 |
| **ORM** | Prisma | 5.x | Type-safe database client | 5.2.2.4 |
| **Authentication** | Passport.js | 0.7.x | SSO strategy support (OAuth, SAML) | 5.2.2.5 |
| **Validation** | Zod | 3.x | Shared schemas with frontend | 5.2.2.6 |
| **Logging** | Winston | 3.x | Structured logging, transports | 5.2.2.7 |
| **Testing** | Jest | 29.x | Unit and integration testing | 5.2.2.8 |
| **API Docs** | Swagger/OpenAPI | 3.x | Auto-generated docs, contract testing | 5.2.2.9 |

**🟢 MVP-Specific:**
- Mock API implementation for Clearwater, Appian, Seismic
- In-memory or Redis sessions (optional)

**🔵 POST-MVP Additions:**
- Kong API Gateway (optional)
- Message queue (Redis Pub/Sub or Cloud Pub/Sub)
- APM integration (Datadog)

### 5.2.3 Database & Caching

| Component | Technology | 🟢 MVP Spec | 🔵 Production Spec | PDF Ref |
|-----------|------------|-----------|------------------|---------|
| **Primary Database** | PostgreSQL | 17.x ⚠️ (Cloud SQL db-custom-1-3840) | 17.x ⚠️ (Cloud SQL db-custom-4-15360 + HA) | 5.2.3.1 |

**Note:** PostgreSQL version updated to 17.x per HSBC recommendations (v15 reported as violation)
| **Caching Layer** | Redis | 7.x (Optional - Basic tier 1GB) | 7.x (Memorystore Standard 5GB HA) | 5.2.3.2 |
| **Object Storage** | Google Cloud Storage | Standard class, 100GB | Multi-region, 1TB, versioning | 5.2.3.3 |

**🔴 DECISION NEEDED:** Include Redis for MVP or use in-memory sessions?

**Recommendation:** Start without Redis for MVP (use in-memory), add for UAT/Production.

## 5.3. Application Architecture Workload

**PDF Reference:** Section 5.3

**🟢 MVP Workload:**
- 20-30 concurrent users
- 10-20 reports/minute
- Dashboard loads: ~100 requests/hour
- Document searches: ~50 requests/hour
- Mock data queries (no external API load)

**🔵 Production Workload:**
- 200 concurrent users
- 100 reports/minute
- Dashboard loads: ~1,000 requests/hour
- Document searches: ~500 requests/hour
- Live API integrations (Clearwater, Appian, Seismic, Qlik)
- Batch ETL: Daily Clearwater refresh (6:00 AM HKT)

**Infrastructure Sizing:** See Section [Infrastructure Architecture](./07-infrastructure-architecture.md) for detailed compute/database specifications.

## 5.4. Sequence Flows

**PDF Reference:** Section 5.4

**🔴 DECISION:** Include sequence diagrams or reference PDF?

**Recommendation:** Reference PDF Section 5.4 for detailed sequence diagrams. Summarize key flows:

**Key Sequence Flows:**

1. **User Login (SSO)** - PDF 5.4.1
   - User → Portal → SSO Provider → Portal → Session created
   - 🟡 BOTH: Same flow (credentials differ MVP/Production)

2. **Dashboard Load** - PDF 5.4.2
   - User → Frontend → BFF → Mock/Live API → Database → Response
   - 🟢 MVP: Mock data from PostgreSQL
   - 🔵 Production: Live Clearwater API + PostgreSQL cache

3. **Report Generation** - PDF 5.4.3
   - User → Request report → BFF → Mock/Live data → PDF generation → Download
   - 🟢 MVP: Mock Clearwater data
   - 🔵 Production: Live Clearwater API

4. **Document Upload** - PDF 5.4.4
   - User → Upload → BFF → GCS storage → Metadata → PostgreSQL
   - 🟢 MVP: Direct to GCS, mock Seismic metadata
   - 🔵 Production: Seismic API integration

**Full Diagrams:** See PDF Section 5.4

## 5.5. Integration Interface Scenarios

**PDF Reference:** Section 5.5

See Section [Data Architecture](./06-data-architecture.md) "External Interfaces: Data Sourcing & Egress Design" for comprehensive integration architecture.

## 5.6. Containerization

**PDF Reference:** Section 5.6

**🟡 BOTH MVP & Production:** Same containerization approach

**Container Strategy:**
```yaml
Frontend Container:
  - Base Image: node:20-alpine
  - Build: Vite production build
  - Runtime: nginx:alpine serving static files
  - Size: ~50MB
  - Deployment: Cloud Run

Backend Container:
  - Base Image: node:20-alpine
  - Runtime: Node.js Express server
  - Size: ~150MB
  - Deployment: Cloud Run
```

**Container Registry:**
- Google Artifact Registry (gcr.io/{project})
- Image tags: {service}:{version}-{git-sha}
- Retention: 30 days (dev), 90 days (production)
- 🔵 Production: Image signing with Binary Authorization

**Docker Compose (Local Development):**
```yaml
version: '3.8'
services:
  frontend:
    build: ./frontend
    ports: ["3000:3000"]
  backend:
    build: ./backend
    ports: ["8080:8080"]
    environment:
      DATABASE_URL: "postgresql://..."
  postgres:
    image: postgres:15
    volumes: ["pgdata:/var/lib/postgresql/data"]
  redis: (optional for MVP)
    image: redis:7-alpine
```

## 5.7. Non-Functional Architecture

**PDF Reference:** Section 5.7

Cross-reference to Section [Requirements](./02-requirements.md) "Non-Functional Requirements" for detailed NFR specifications.

**Key Non-Functional Patterns:**

| Pattern | 🟢 MVP Implementation | 🔵 Production Implementation | PDF Ref |
|---------|---------------------|----------------------------|---------|
| **Caching** | Optional Redis or in-memory | Redis HA cluster with partitioning | 5.7.1 |
| **Rate Limiting** | Cloud Run default limits | API Gateway + custom limits per endpoint | 5.7.2 |
| **Circuit Breaker** | Basic timeout + retry (3 attempts) | Advanced circuit breaker pattern | 5.7.3 |
| **Health Checks** | HTTP /health endpoint | Multi-level health (DB, cache, external APIs) | 5.7.4 |
| **Logging** | Winston to GCP Logging | + Datadog APM, distributed tracing | 5.7.5 |
| **Monitoring** | GCP Monitoring (free tier) | Datadog OR GCP enhanced | 5.7.6 |

## 5.8. Application Design Patterns & Associated Tooling

**PDF Reference:** Section 5.8

**Design Patterns Used:**

| Pattern | Use Case | Implementation | PDF Ref |
|---------|----------|----------------|---------|
| **Backend-for-Frontend (BFF)** | 🟢 MVP backend | Express API serving React frontend | 5.8.1 |
| **Repository Pattern** | Data access abstraction | Prisma ORM with repository layer | 5.8.2 |
| **Factory Pattern** | Mock vs Production API switching | Config-driven factory for API clients | 5.8.3 |
| **Adapter Pattern** | External API integration | Adapters for Clearwater, Seismic, Qlik | 5.8.4 |
| **Observer Pattern** | Real-time updates | WebSocket for notifications (🔵 POST-MVP) | 5.8.5 |
| **Singleton Pattern** | Database connection pooling | Prisma client singleton | 5.8.6 |

**Associated Tooling:**

| Tool | Purpose | 🟢 MVP | 🔵 Production | PDF Ref |
|------|---------|--------|--------------|---------|
| **ESLint** | Code quality, linting | ✅ | ✅ | 5.8.7 |
| **Prettier** | Code formatting | ✅ | ✅ | 5.8.8 |
| **Jest** | Unit testing | ✅ | ✅ | 5.8.9 |
| **Playwright** | E2E testing | Optional | ✅ | 5.8.10 |
| **k6** | Load testing | Optional | ✅ | 5.8.11 |
| **Swagger** | API documentation | ✅ | ✅ | 5.8.12 |

---

**Related Pages:**
- [Technical Requirements Overview](./00-overview.md)
- [Requirements](./02-requirements.md)
- [Business Architecture](./04-business-architecture.md)
- [Data Architecture](./06-data-architecture.md)
- [Infrastructure Architecture](./07-infrastructure-architecture.md)
