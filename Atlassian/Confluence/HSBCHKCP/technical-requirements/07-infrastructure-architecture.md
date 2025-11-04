---
confluence_page_id: "TBD"
confluence_url: "TBD"
title: "07. Infrastructure (Physical) Architecture"
space_key: "HSBCHKCP"
space_name: "HSBCHK-Client-Portal"
version: 1
type: "page"
parent_id: "5308451"
status: "Draft"
last_synced: "2025-10-26T00:00:00Z"
---

# 7. INFRASTRUCTURE (PHYSICAL) ARCHITECTURE

**PDF Reference:** Section 7

## 7.1. Technology Selection

**PDF Reference:** Section 7.1

**🟢 MVP Technology Selection:**

| Category | Technology | Rationale | PDF Ref |
|----------|------------|-----------|---------|
| **Cloud Platform** | Google Cloud Platform (GCP) | Fast approval, managed services, cost-effective | 7.1.1 |
| **Compute** | Cloud Run | Serverless, auto-scaling, pay-per-use | 7.1.2 |
| **Database** | Cloud SQL (PostgreSQL 15.x) | Managed, auto-backups, HA option | 7.1.3 |
| **Storage** | Google Cloud Storage | Object storage, versioning, lifecycle mgmt | 7.1.4 |
| **Caching** | Memorystore (Redis) - Optional | Managed Redis, optional for MVP | 7.1.5 |
| **CDN** | None for MVP | Add Cloud CDN for production | 7.1.6 |
| **Load Balancer** | Cloud Load Balancer | HTTPS termination, health checks | 7.1.7 |

**🔵 Production Additions:**
- Cloud Armor (WAF)
- Cloud CDN
- Cloud KMS (customer-managed encryption keys)
- Multi-region deployment (🔴 TBC)

**🔴 DECISION NEEDED:** GCP Hosting Approval by end of Week 2 (Siu Kit FONG)

## 7.2. Environments & Hosting

**PDF Reference:** Section 7.2

| Environment | 🟢 MVP | 🔵 Production | Purpose | Users | Data | PDF Ref |
|-------------|--------|--------------|---------|-------|------|---------|
| **DEV** | ✅ | ✅ | Development & unit testing | 10 concurrent | Synthetic mock | 7.2.1 |
| **UAT** | ✅ | ✅ | User acceptance testing | 30 concurrent | Mock (MVP) / Anonymized (Prod) | 7.2.2 |
| **PREPROD** | ❌ | 🔴 **TBC** | Pre-production validation | 50 concurrent | Production-like | 7.2.3 |
| **PROD** | ❌ | ✅ | Production | 200 concurrent | Live customer data | 7.2.4 |

**🔴 DECISION NEEDED:** Is PREPROD environment required?
- **Impact:** $2-3k/month additional cost, deployment complexity
- **Recommendation:** Skip for MVP; add for production if CAB requires
- **Owner:** Siu Kit FONG / Edgar Gehringer

**MVP Environment Strategy:**
- DEV: Local + shared Cloud Run environment
- UAT: Pilot user testing (20-30 users)
- PROD: Not deployed until Post-MVP

**Production Environment Strategy:**
- DEV: Continuous integration
- UAT: Regression testing, user training
- PREPROD: Final validation (if approved)
- PROD: Live with 200+ users

## 7.3. Infrastructure Solution Design

**PDF Reference:** Section 7.3

### 7.3.1 MVP Infrastructure (🟢 Q4 2025)

**Compute:**
```yaml
Frontend (Cloud Run):
  Container: React SPA (nginx)
  Instances: 2-5 (auto-scale on CPU >60%)
  vCPU: 1 per instance
  Memory: 512MB per instance

Backend (Cloud Run):
  Container: Node.js Express API
  Instances: 2-5 (auto-scale on CPU >70%)
  vCPU: 2 per instance
  Memory: 2GB per instance
```

**Database:**
```yaml
Cloud SQL (PostgreSQL 15.x):
  Machine: db-custom-1-3840 (1 vCPU, 3.75GB RAM)
  Storage: 50GB SSD
  Backups: Weekly, 7-day retention
  HA: Not required for MVP
  Replicas: None
```

**Storage:**
```yaml
Google Cloud Storage:
  documents-mvp: 100GB, Standard class
  static-assets: 10GB, Standard class
  Versioning: Disabled
  Lifecycle: None
```

**Networking:**
```yaml
Load Balancer:
  Type: HTTPS Load Balancer
  SSL: Managed certificate (auto-renew)
  Health checks: HTTP /health
```

**Estimated MVP Cost:**
```
Compute (Cloud Run): $200-400/month
Database (Cloud SQL): $150-250/month
Storage (GCS): $10-20/month
Networking: $50-100/month
Logging/Monitoring: $50-100/month (free tier + overages)
Redis (if included): $50-100/month
----------------------------------------
TOTAL: $500-$1,000/month (DEV + UAT)
```

### 7.3.2 Production Infrastructure (🔵 Q1-Q2 2026)

**Compute:**
```yaml
Frontend (Cloud Run):
  Instances: 5-20 (auto-scale)
  vCPU: 2 per instance
  Memory: 1GB per instance

Backend (Cloud Run):
  Instances: 5-20 (auto-scale)
  vCPU: 4 per instance
  Memory: 4GB per instance
```

**Database:**
```yaml
Cloud SQL (PostgreSQL 15.x):
  Machine: db-custom-4-15360 (4 vCPU, 15GB RAM)
  Storage: 500GB SSD (auto-grow)
  Backups: Daily, 30-day retention
  HA: Multi-zone enabled
  Replicas: 2 read replicas
  PITR: Point-in-time recovery enabled
```

**Storage:**
```yaml
Google Cloud Storage:
  documents-prod: 1TB, Multi-region
  static-assets-prod: 100GB, Multi-region
  Versioning: Enabled
  Lifecycle: Archive after 90 days
  CDN: Cloud CDN enabled
```

**Security:**
```yaml
Cloud Armor (WAF):
  DDoS protection
  OWASP Top 10 rules
  Rate limiting per IP/endpoint
  Geo-restrictions (if required)

Cloud KMS:
  Database encryption keys (90-day rotation)
  Application secrets encryption
```

**Estimated Production Cost:**
```
Compute (Cloud Run): $1,500-2,500/month
Database (Cloud SQL HA + replicas): $1,200-1,800/month
Storage (GCS multi-region): $200-300/month
CDN (Cloud CDN): $100-200/month
Networking (LB + egress): $300-500/month
Cloud Armor (WAF): $200-300/month
Monitoring (Datadog OR GCP): $500-1,000/month
Logging & Audit: $200-300/month
Redis (Memorystore HA): $200-300/month
Backups: $100-200/month
----------------------------------------
TOTAL: $4,500-$7,100/month (all environments)
```

**📊 Aligns with PDF estimate of $5,000-8,000/month**

## 7.4. Scalability

**PDF Reference:** Section 7.4

**🟢 MVP Scalability:**
- Cloud Run auto-scaling (2-5 instances)
- Database: Single instance (1 vCPU) sufficient for 20-30 users
- Horizontal scaling capability built-in

**🔵 Production Scalability:**

| Component | Scaling Strategy | Target | PDF Ref |
|-----------|------------------|--------|---------|
| **Frontend** | Horizontal (Cloud Run) | 5-20 instances | 7.4.1 |
| **Backend** | Horizontal (Cloud Run) | 5-20 instances | 7.4.2 |
| **Database** | Vertical (4 vCPU) + Read Replicas (2) | 200 concurrent users | 7.4.3 |
| **Cache** | Redis Standard HA (5GB) | High throughput | 7.4.4 |
| **Storage** | Cloud Storage (auto-scale) | Unlimited | 7.4.5 |

**Load Testing Targets (Production):**
- 200 concurrent users (steady state)
- 300 concurrent users (peak/stress test)
- 100 reports/minute
- 24-hour endurance test

## 7.5. Availability & Recovery

**PDF Reference:** Section 7.5

### 7.5.1 Availability Targets

| Metric | 🟢 MVP | 🔵 Production | PDF Ref |
|--------|--------|--------------|---------|
| **Uptime SLA** | Best effort (no SLA) | 99.5% (99.9% business hours) | 7.5.1 |
| **Maintenance Windows** | As needed | Sundays 12AM-6AM HKT | 7.5.2 |
| **RTO** (Recovery Time) | 24 hours | 8 hours | 7.5.3 |
| **RPO** (Recovery Point) | 24 hours | 4 hours | 7.5.4 |

### 7.5.2 Backup Strategy

**🟢 MVP:**
- Cloud SQL: Weekly automated backups (7-day retention)
- Manual exports before major changes
- GCS: No versioning
- No cross-region replication

**🔵 Production:**
- Cloud SQL: Daily backups (30-day retention) + PITR
- GCS: Versioning enabled
- Cross-region backup replication (if multi-region approved)
- Quarterly DR drills

### 7.5.3 Disaster Recovery

**🔴 DECISION NEEDED:** Multi-Region Deployment

| Option | Infrastructure | Cost | PDF Ref |
|--------|---------------|------|---------|
| **Option A** | Single region (asia-east1 HK) + multi-zone HA | Base cost | 7.5.3.1 |
| **Option B** | Multi-region (asia-east1 + asia-southeast1) | ~2x cost | 7.5.3.2 |

**Recommendation:** Option A for MVP/initial production; evaluate Option B if business requires

**Owner:** Siu Kit FONG / Edgar Gehringer
**Deadline:** End of Month 1

---

**Related Pages:**
- [Technical Requirements Overview](./00-overview.md)
- [Application Architecture](./05-application-architecture.md)
- [Data Architecture](./06-data-architecture.md)
- [Security Architecture](./08-security-architecture.md)
